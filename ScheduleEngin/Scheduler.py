from __future__ import annotations

import logging
import threading
import time

from ScheduleEngin.Models import (
    DAYS_PER_WEEK,
    DAY_START_MIN,
    DAY_END_MIN,
    GRID_MINUTES,
    MANUAL_LEVEL_WEIGHT,
    ManualConflict,
    Offering,
    ProgressState,
    RelaxLevel,
    ScheduleResult,
    TimeSlot,
    Violation,
)
from ScheduleEngin.Validator import (
    classify_schedule,
    cluster_map,
    compute_soft_violations,
    group_by_major_term,
    has_free_time_defined,
    slots_overlap,
    validate_full_schedule,
)

_logger = logging.getLogger(__name__)

IMPROVE_MAX_PASSES = 5
IMPROVE_TIME_LIMIT = 8.0

WEIGHT_NEW_DAY = 8
WEIGHT_GAP_HALF_HOUR = 1
WEIGHT_FACULTY_HOP = 12
WEIGHT_DISPERSION_DAY = 2
WEIGHT_MISSING_PROFESSOR = 25
WEIGHT_MISSING_ROOM = 25

_engine_lock = threading.Lock()
_engine: "SchedulerEngine | None" = None
_engine_thread: threading.Thread | None = None


class _CancelToken:
    __slots__ = ("flag",)

    def __init__(self) -> None:
        self.flag = threading.Event()

    def set(self) -> None:
        self.flag.set()

    def clear(self) -> None:
        self.flag.clear()

    def is_set(self) -> bool:
        return self.flag.is_set()


class _Cancelled(Exception):
    pass


class SchedulerEngine:
    def __init__(
        self,
        context: dict,
        majors: list[str],
        terms: list[int],
        overrides: dict | None = None,
        course_setups: dict | None = None,
        optional_courses: list[str] | None = None,
    ) -> None:
        self.context = context
        self.majors = [str(m) for m in (majors or [])]
        self.terms = [int(t) for t in (terms or [])]
        self.overrides = overrides or {}
        self.course_setups = course_setups or {}
        self.optional_courses = {
            str(c).strip() for c in (optional_courses or []) if str(c).strip()
        }

        self.progress = ProgressState()
        self._cancel_token = _CancelToken()
        self.last_result: ScheduleResult | None = None
        self._start_time = 0.0

        self.group_members: dict[tuple[str, int], list[str]] = {}
        self.cluster_groups: dict[int, list[tuple[str, int]]] = {}
        self.group_cluster: dict[tuple[str, int], int] = {}
        self.preferred_days: dict[int, set[int]] = {}

        self._build_lookups()
        self._build_offerings()
        self._build_indexes()

    def _build_lookups(self) -> None:
        context = self.context
        self.professors = {p["code"]: p for p in context.get("professors", [])}
        self.rooms = {r["code"]: r for r in context.get("rooms", [])}
        self.buildings = {b["code"]: b for b in context.get("buildings", [])}
        self.courses = {c["code"]: c for c in context.get("courses", [])}

        self.course_professors: dict[str, list[str]] = {}
        for p in context.get("professors", []):
            for cc in p.get("course_codes", []):
                self.course_professors.setdefault(cc, []).append(p["code"])

        self.professor_free = {
            p["code"]: p.get("free_intervals", {})
            for p in context.get("professors", [])
        }
        self.room_free = {
            r["code"]: r.get("free_intervals", {})
            for r in context.get("rooms", [])
        }
        self.room_type_map = {
            r["code"]: r.get("room_type_code") for r in context.get("rooms", [])
        }
        self.room_faculty = {
            r["code"]: self.buildings.get(r.get("building_code", ""), {}).get(
                "faculty_code", ""
            )
            for r in context.get("rooms", [])
        }

        self.rooms_by_type: dict[str, list[str]] = {}
        for r in context.get("rooms", []):
            rt = r.get("room_type_code")
            if rt:
                self.rooms_by_type.setdefault(rt, []).append(r["code"])

        self.all_room_codes = [r["code"] for r in context.get("rooms", [])]

    def _merged_setups_map(self) -> dict[str, dict]:
        result: dict[str, dict] = {}
        for s in self.context.get("course_setups", []) or []:
            try:
                cc = str(s.get("course_code") or "")
                if not cc:
                    continue
                if cc in result:
                    continue
                result[cc] = {
                    "num_offerings": int(s.get("num_offerings", 1)),
                    "parallel_with": [
                        str(x) for x in (s.get("parallel_with", []) or [])
                    ],
                }
            except (TypeError, ValueError):
                continue
        for cc, info in self.course_setups.items():
            cc_s = str(cc)
            if not cc_s:
                continue
            if isinstance(info, dict):
                try:
                    num = int(info.get("num_offerings", 1))
                except (TypeError, ValueError):
                    num = 1
                parallel = info.get("parallel_with", []) or []
                if not isinstance(parallel, list):
                    parallel = []
                result[cc_s] = {
                    "num_offerings": num,
                    "parallel_with": [str(x) for x in parallel],
                }
        return result

    def _detect_parallel_cycle(
        self,
        setups: dict[str, dict],
        selected_codes: set[str],
    ) -> None:
        visited: set[str] = set()
        stack: set[str] = set()

        def dfs(node: str) -> bool:
            if node in stack:
                return True
            if node in visited:
                return False
            visited.add(node)
            stack.add(node)
            for nxt in setups.get(node, {}).get("parallel_with", []) or []:
                if nxt in selected_codes and nxt in setups and dfs(nxt):
                    return True
            stack.discard(node)
            return False

        for node in setups:
            if node in selected_codes and dfs(node):
                raise ValueError(
                    f"چرخه در parallel_with شناسایی شد (شروع از «{node}»)"
                )

    def _is_auto_selected(self, course: dict) -> bool:
        if course.get("major_code") not in self.majors:
            return False
        if int(course.get("term", 0)) not in self.terms:
            return False
        if bool(course.get("is_optional", False)):
            return str(course.get("code")) in self.optional_courses
        return True

    def _build_offerings(self) -> None:
        self.offerings: dict[str, Offering] = {}

        selected = [
            c for c in self.context.get("courses", [])
            if self._is_auto_selected(c)
        ]
        selected_codes = {str(c["code"]) for c in selected}

        setups_all = self._merged_setups_map()
        setups = {
            cc: info for cc, info in setups_all.items() if cc in selected_codes
        }

        self._detect_parallel_cycle(setups_all, selected_codes)

        absorbed: set[str] = set()
        extras_map: dict[str, list[str]] = {}

        for cc in sorted(setups.keys()):
            if cc in absorbed:
                continue
            try:
                num = int(setups[cc].get("num_offerings", 1))
            except (TypeError, ValueError):
                num = 1
            if num <= 0:
                continue
            for pc in setups[cc].get("parallel_with", []) or []:
                if pc == cc:
                    continue
                if pc not in selected_codes:
                    _logger.debug(
                        "parallel_with references missing/unselected course %s", pc
                    )
                    continue
                if pc in absorbed:
                    continue
                absorbed.add(pc)
                extras_map.setdefault(cc, []).append(pc)

        counter = 0

        for course in selected:
            cc = str(course["code"])
            if cc in absorbed:
                continue

            has_setup = cc in setups
            if has_setup:
                try:
                    num = int(setups[cc].get("num_offerings", 1))
                except (TypeError, ValueError):
                    num = 1
            else:
                num = 1
            if num <= 0:
                continue

            extras_groups: list[tuple[str, int]] = []
            for pc in extras_map.get(cc, []):
                for sel_course in selected:
                    if str(sel_course["code"]) == pc:
                        extras_groups.append(
                            (str(sel_course["major_code"]), int(sel_course["term"]))
                        )
                        break

            for i in range(1, num + 1):
                counter += 1
                if has_setup:
                    code = f"OFF-{counter:04d}-{i}"
                else:
                    code = f"OFF-{counter:04d}"
                while code in self.offerings:
                    counter += 1
                    if has_setup:
                        code = f"OFF-{counter:04d}-{i}"
                    else:
                        code = f"OFF-{counter:04d}"
                offering = Offering.from_course(course, code)
                offering.offering_index = i
                offering.extra_groups = list(extras_groups)
                self.offerings[code] = offering

        for add in self.overrides.get("add", []) or []:
            course_code = add.get("course_code")
            course = self.courses.get(course_code)
            if not course:
                continue
            counter += 1
            code = str(add.get("code") or f"OFF-{counter:04d}")
            while code in self.offerings:
                counter += 1
                code = f"OFF-{counter:04d}"
            offering = Offering.from_course(course, code)
            if add.get("professor_code"):
                offering.assign_professor(add["professor_code"])
            if add.get("room_code"):
                offering.assign_room(add["room_code"])
            if add.get("lock_professor"):
                offering.lock_professor = True
            if add.get("lock_room"):
                offering.lock_room = True
            if add.get("lock_slot") and add.get("slot"):
                offering.lock_slot = True
                try:
                    offering.slot = TimeSlot.from_dict(add["slot"])
                except Exception:
                    offering.slot = None
            if add.get("locked"):
                offering.locked = True
                if not offering.slot and add.get("slot"):
                    try:
                        offering.slot = TimeSlot.from_dict(add["slot"])
                    except Exception:
                        pass
            for c in add.get("manual_conflicts", []) or []:
                try:
                    offering.manual_conflicts.append(ManualConflict.from_dict(c))
                except Exception:
                    pass
            self.offerings[code] = offering

        for code in self.overrides.get("remove", []) or []:
            self.offerings.pop(str(code), None)

        patch = self.overrides.get("patch", {}) or {}
        for code, data in patch.items():
            offering = self.offerings.get(code)
            if not offering:
                continue
            if "professor_code" in data:
                offering.assign_professor(data["professor_code"])
            if "room_code" in data:
                offering.assign_room(data["room_code"])
            if "lock_professor" in data:
                offering.lock_professor = bool(data["lock_professor"])
            if "lock_room" in data:
                offering.lock_room = bool(data["lock_room"])
            if "lock_slot" in data:
                offering.lock_slot = bool(data["lock_slot"])
            if "locked" in data:
                offering.locked = bool(data["locked"])
            if "session_minutes" in data:
                try:
                    offering.session_minutes = int(data["session_minutes"])
                except (TypeError, ValueError):
                    pass
            if "slot" in data:
                if data["slot"]:
                    try:
                        offering.slot = TimeSlot.from_dict(data["slot"])
                    except Exception:
                        pass
                else:
                    offering.slot = None
            if "manual_conflicts" in data:
                offering.manual_conflicts = []
                for c in data["manual_conflicts"] or []:
                    try:
                        offering.manual_conflicts.append(ManualConflict.from_dict(c))
                    except Exception:
                        pass
            if "extra_groups" in data:
                groups: list[tuple[str, int]] = []
                for g in data["extra_groups"] or []:
                    try:
                        if isinstance(g, (list, tuple)) and len(g) >= 2:
                            groups.append((str(g[0]), int(g[1])))
                    except (TypeError, ValueError):
                        continue
                offering.extra_groups = groups

    def _build_indexes(self) -> None:
        self.group_members = {}
        for code, offering in self.offerings.items():
            for g in offering.all_groups:
                self.group_members.setdefault(g, []).append(code)

        self.group_cluster = cluster_map(self.offerings.values())

        self.cluster_groups = {}
        for group, cid in self.group_cluster.items():
            self.cluster_groups.setdefault(cid, []).append(group)

        ordered = sorted(
            self.cluster_groups.keys(),
            key=lambda cid: (
                -len(self.cluster_groups[cid]),
                sorted(self.cluster_groups[cid])[0],
            ),
        )
        total = max(1, len(ordered))
        self.preferred_days = {}
        for idx, cid in enumerate(ordered):
            centre = (idx * DAYS_PER_WEEK) // total
            span = 2 if total <= DAYS_PER_WEEK else 1
            days = {
                d for d in range(centre, min(DAYS_PER_WEEK, centre + span))
            }
            self.preferred_days[cid] = days or {centre}

        self.cluster_of_code: dict[str, int] = {}
        for code, offering in self.offerings.items():
            cid = self.group_cluster.get(offering.group_key)
            self.cluster_of_code[code] = cid if cid is not None else -1

    def cancel(self) -> None:
        self._cancel_token.set()

    def _is_cancelled(self) -> bool:
        return self._cancel_token.is_set()

    def _professor_fits(self, prof_code: str | None, slot: TimeSlot) -> bool:
        if not prof_code:
            return False
        intervals = self.professor_free.get(prof_code)
        if not has_free_time_defined(intervals):
            return True
        for ps, pe in intervals.get(slot.day, []):
            if ps <= slot.start_min and slot.end_min <= pe:
                return True
        return False

    def _room_fits(self, room_code: str | None, slot: TimeSlot) -> bool:
        if not room_code:
            return False
        intervals = self.room_free.get(room_code)
        if not has_free_time_defined(intervals):
            return True
        for rs, re in intervals.get(slot.day, []):
            if rs <= slot.start_min and slot.end_min <= re:
                return True
        return False

    def _manual_weight_between(self, a: Offering, b: Offering) -> int:
        weight = 0
        for conflict in a.manual_conflicts:
            if conflict.with_course_code == b.course_code:
                weight = max(weight, MANUAL_LEVEL_WEIGHT.get(int(conflict.level), 0))
        for conflict in b.manual_conflicts:
            if conflict.with_course_code == a.course_code:
                weight = max(weight, MANUAL_LEVEL_WEIGHT.get(int(conflict.level), 0))
        return weight

    def _gap_sum(self, slots: list[TimeSlot]) -> int:
        if len(slots) < 2:
            return 0
        ordered = sorted(slots, key=lambda s: s.start_min)
        return sum(
            max(0, b.start_min - a.end_min) for a, b in zip(ordered, ordered[1:])
        )

    def _group_slots(
        self,
        code: str,
        assignment: dict[str, TimeSlot],
    ) -> list[tuple[tuple[str, int], list[TimeSlot]]]:
        offering = self.offerings[code]
        result: list[tuple[tuple[str, int], list[TimeSlot]]] = []
        seen: set[str] = set()
        for group in offering.all_groups:
            slots: list[TimeSlot] = []
            for other in self.group_members.get(group, []):
                if other == code or other in seen:
                    continue
                other_slot = assignment.get(other)
                if other_slot is not None:
                    seen.add(other)
                    slots.append(other_slot)
            result.append((group, slots))
        return result

    def _fits_groups(self, code: str, slot: TimeSlot, assignment: dict[str, TimeSlot]) -> bool:
        for _, slots in self._group_slots(code, assignment):
            for existing in slots:
                if slots_overlap(slot, existing):
                    return False
        return True

    def _position_cost(
        self,
        code: str,
        slot: TimeSlot,
        assignment: dict[str, TimeSlot],
    ) -> tuple[int, int, int, int]:
        offering = self.offerings[code]

        manual = 0
        for other_code, other_slot in assignment.items():
            if other_code == code:
                continue
            if not slots_overlap(slot, other_slot):
                continue
            manual += self._manual_weight_between(offering, self.offerings[other_code])

        cohesion = 0
        seen: set[str] = set()
        for group, slots in self._group_slots(code, assignment):
            day_slots = [s for s in slots if s.day == slot.day]
            new_day = 0 if day_slots else 1
            gap_increase = self._gap_sum(day_slots + [slot]) - self._gap_sum(day_slots)
            if group != offering.group_key and group in seen:
                continue
            seen.add(group)
            cohesion += new_day * WEIGHT_NEW_DAY
            cohesion += max(0, gap_increase) * WEIGHT_GAP_HALF_HOUR

        day_distance = 0
        preferred = self.preferred_days.get(self.cluster_of_code.get(code, -1), set())
        if preferred and slot.day not in preferred:
            day_distance = min(abs(slot.day - d) for d in preferred)
            cohesion += day_distance * WEIGHT_DISPERSION_DAY

        return (manual, cohesion, slot.day, slot.start_min)

    def _busy_with(
        self,
        busy: dict[str, list[tuple[str, TimeSlot]]],
        resource: str,
        code: str,
        slot: TimeSlot,
    ) -> bool:
        for other_code, other_slot in busy.get(resource, []):
            if other_code == code:
                continue
            if slots_overlap(slot, other_slot):
                return True
        return False

    def _professor_candidates(self, offering: Offering) -> list[str]:
        if offering.lock_professor:
            return [offering.professor_code] if offering.professor_code else []
        candidates = list(self.course_professors.get(offering.course_code, []))
        if offering.professor_code:
            if offering.professor_code in candidates:
                candidates.remove(offering.professor_code)
            candidates.insert(0, offering.professor_code)
        return candidates

    def _room_candidates(self, offering: Offering) -> list[str]:
        if offering.lock_room:
            return [offering.room_code] if offering.room_code else []
        if offering.room_type_code:
            candidates = list(self.rooms_by_type.get(offering.room_type_code, []))
        else:
            candidates = list(self.all_room_codes)
        if offering.room_code and offering.room_code in candidates:
            candidates.remove(offering.room_code)
            candidates.insert(0, offering.room_code)
        return candidates

    def _pick_professor(
        self,
        offering: Offering,
        slot: TimeSlot,
        busy: dict[str, list[tuple[str, TimeSlot]]],
        code: str = "",
    ) -> str | None:
        for professor in self._professor_candidates(offering):
            if not self._professor_fits(professor, slot):
                continue
            if self._busy_with(busy, professor, code, slot):
                continue
            return professor
        return None

    def _pick_room(
        self,
        offering: Offering,
        slot: TimeSlot,
        busy: dict[str, list[tuple[str, TimeSlot]]],
        code: str = "",
    ) -> str | None:
        for room in self._room_candidates(offering):
            if not self._room_fits(room, slot):
                continue
            if self._busy_with(busy, room, code, slot):
                continue
            return room
        return None

    def _resource_cost(
        self,
        code: str,
        slot: TimeSlot,
        assignment: dict[str, TimeSlot],
        prof_busy: dict[str, list[tuple[str, TimeSlot]]],
        room_busy: dict[str, list[tuple[str, TimeSlot]]],
    ) -> int:
        offering = self.offerings[code]
        cost = 0
        if not offering.lock_professor:
            if self._pick_professor(offering, slot, prof_busy, code) is None:
                cost += WEIGHT_MISSING_PROFESSOR
        if not offering.lock_room:
            if self._pick_room(offering, slot, room_busy, code) is None:
                cost += WEIGHT_MISSING_ROOM
        return cost

    def _local_cost(
        self,
        code: str,
        slot: TimeSlot,
        assignment: dict[str, TimeSlot],
        prof_busy: dict[str, list[tuple[str, TimeSlot]]],
        room_busy: dict[str, list[tuple[str, TimeSlot]]],
    ) -> int:
        manual, cohesion, _, _ = self._position_cost(code, slot, assignment)
        return manual + cohesion + self._resource_cost(
            code, slot, assignment, prof_busy, room_busy
        )

    def _fixed_assignments(self) -> tuple[dict[str, TimeSlot], list[str]]:
        assignment: dict[str, TimeSlot] = {}
        invalid: list[str] = []

        for code, offering in self.offerings.items():
            if not offering.has_valid_duration:
                invalid.append(code)
                continue
            if not offering.lock_slot or offering.slot is None:
                continue
            assignment[code] = offering.slot

        return assignment, invalid

    def _cluster_order(self) -> list[int]:
        return sorted(
            self.cluster_groups.keys(),
            key=lambda cid: (
                -len(self.cluster_groups[cid]),
                sorted(self.cluster_groups[cid])[0],
            ),
        )

    def _cluster_codes(self, cid: int) -> list[str]:
        codes: list[str] = []
        seen: set[str] = set()
        for group in self.cluster_groups.get(cid, []):
            for code in self.group_members.get(group, []):
                if code in seen:
                    continue
                seen.add(code)
                codes.append(code)
        return codes

    def _place_offerings(self) -> tuple[dict[str, TimeSlot], list[str]]:
        assignment, invalid = self._fixed_assignments()
        unplaced: list[str] = []

        for cid in self._cluster_order():
            if self._is_cancelled():
                raise _Cancelled()

            pending = [
                code for code in self._cluster_codes(cid)
                if code not in assignment and code not in invalid
            ]
            pending.sort(
                key=lambda c: (
                    -int(self.offerings[c].session_minutes or 0),
                    -len(self.offerings[c].all_groups),
                    c,
                )
            )

            for code in pending:
                offering = self.offerings[code]
                duration = offering.effective_minutes
                best_slot: TimeSlot | None = None
                best_cost: tuple[int, int, int, int] | None = None

                for day in range(DAYS_PER_WEEK):
                    for start in range(
                        DAY_START_MIN, DAY_END_MIN - duration + 1, GRID_MINUTES
                    ):
                        slot = TimeSlot(day=day, start_min=start, end_min=start + duration)
                        if not self._fits_groups(code, slot, assignment):
                            continue
                        cost = self._position_cost(code, slot, assignment)
                        if best_cost is None or cost < best_cost:
                            best_cost = cost
                            best_slot = slot

                if best_slot is None:
                    unplaced.append(code)
                    continue

                assignment[code] = best_slot

        return assignment, unplaced + invalid

    def _assign_resources(self, assignment: dict[str, TimeSlot]) -> None:
        self.professor_assignment: dict[str, str | None] = {}
        self.room_assignment: dict[str, str | None] = {}

        prof_busy: dict[str, list[tuple[str, TimeSlot]]] = {}
        room_busy: dict[str, list[tuple[str, TimeSlot]]] = {}
        room_usage: dict[str, int] = {}

        codes = [c for c in self.offerings if c in assignment]
        codes.sort(
            key=lambda c: (
                0 if self.offerings[c].lock_professor else 1,
                0 if self.offerings[c].lock_room else 1,
                -int(self.offerings[c].session_minutes or 0),
                c,
            )
        )

        for code in codes:
            offering = self.offerings[code]
            slot = assignment[code]

            if offering.lock_professor:
                professor = offering.professor_code
            else:
                professor = self._pick_professor(offering, slot, prof_busy, code)
            self.professor_assignment[code] = professor
            if professor:
                prof_busy.setdefault(professor, []).append((code, slot))

            if offering.lock_room:
                room = offering.room_code
            else:
                candidates = self._room_candidates(offering)
                candidates.sort(key=lambda r: (room_usage.get(r, 0), r))
                room = None
                for candidate in candidates:
                    if not self._room_fits(candidate, slot):
                        continue
                    if self._busy_with(room_busy, candidate, code, slot):
                        continue
                    room = candidate
                    break
            self.room_assignment[code] = room
            if room:
                room_busy.setdefault(room, []).append((code, slot))
                room_usage[room] = room_usage.get(room, 0) + 1

    def _improve(self, assignment: dict[str, TimeSlot]) -> dict[str, TimeSlot]:
        if len(self.offerings) < 2:
            return assignment

        start = time.time()
        current = dict(assignment)

        for _ in range(IMPROVE_MAX_PASSES):
            if self._is_cancelled() or time.time() - start > IMPROVE_TIME_LIMIT:
                break

            offerings = self._materialize(current)
            soft = compute_soft_violations(
                offerings,
                room_faculty=self.room_faculty,
                compactness_days_threshold=5,
                gap_minutes_threshold=60,
            )

            problematic: dict[str, int] = {}
            for violation in soft:
                if violation.code.startswith("PLACEHOLDER") or violation.code.startswith("LOCKED"):
                    continue
                severity = int(violation.level)
                if violation.offering_code:
                    problematic[violation.offering_code] = max(
                        problematic.get(violation.offering_code, 0), severity
                    )
                    context = violation.context or {}
                    for key in ("offering_a", "offering_b"):
                        other = context.get(key)
                        if other:
                            problematic[str(other)] = max(
                                problematic.get(str(other), 0), severity
                            )
                    continue
                major = violation.context.get("major")
                term = violation.context.get("term")
                if major is None or term is None:
                    continue
                for member in self.group_members.get((str(major), int(term)), []):
                    problematic[member] = max(problematic.get(member, 0), severity)

            if not problematic:
                break

            prof_busy: dict[str, list[tuple[str, TimeSlot]]] = {}
            room_busy: dict[str, list[tuple[str, TimeSlot]]] = {}
            for code, slot in current.items():
                professor = self.professor_assignment.get(code)
                room = self.room_assignment.get(code)
                if professor:
                    prof_busy.setdefault(professor, []).append((code, slot))
                if room:
                    room_busy.setdefault(room, []).append((code, slot))

            improved = False
            for code in sorted(problematic.keys(), key=lambda c: (-problematic[c], c)):
                if self._is_cancelled() or time.time() - start > IMPROVE_TIME_LIMIT:
                    break
                offering = self.offerings.get(code)
                if offering is None or offering.lock_slot:
                    continue
                current_slot = current.get(code)
                if current_slot is None:
                    continue

                baseline = self._local_cost(
                    code, current_slot, current, prof_busy, room_busy
                )
                duration = offering.effective_minutes
                best_slot: TimeSlot | None = None
                best_cost = baseline

                for day in range(DAYS_PER_WEEK):
                    for start_min in range(
                        DAY_START_MIN, DAY_END_MIN - duration + 1, GRID_MINUTES
                    ):
                        slot = TimeSlot(
                            day=day, start_min=start_min, end_min=start_min + duration
                        )
                        if slot == current_slot:
                            continue
                        trial = dict(current)
                        trial[code] = slot
                        if not self._fits_groups(code, slot, trial):
                            continue
                        cost = self._local_cost(code, slot, trial, prof_busy, room_busy)
                        if cost < best_cost:
                            best_cost = cost
                            best_slot = slot

                if best_slot is not None:
                    current[code] = best_slot
                    improved = True

            if not improved:
                break

        return current

    def _materialize(self, assignment: dict[str, TimeSlot]) -> list[Offering]:
        result: list[Offering] = []
        for code, offering in self.offerings.items():
            clone = offering.clone()
            slot = assignment.get(code)
            if slot is not None:
                clone.slot = slot
                clone.assign_professor(self.professor_assignment.get(code))
                clone.assign_room(self.room_assignment.get(code))
            result.append(clone)
        return result

    def _evaluate(
        self,
        assignment: dict[str, TimeSlot],
    ) -> tuple[list[Violation], list[Offering], dict, int]:
        offerings = self._materialize(assignment)

        _, violations = validate_full_schedule(
            offerings,
            professor_free=self.professor_free,
            room_free=self.room_free,
            room_faculty=self.room_faculty,
            room_type=self.room_type_map,
        )

        classification = classify_schedule(offerings, violations)

        by_level: dict[int, int] = {}
        for violation in violations:
            by_level[int(violation.level)] = by_level.get(int(violation.level), 0) + 1

        relaxations: list[dict] = []
        for level in sorted(by_level.keys()):
            if level >= int(RelaxLevel.HARD):
                continue
            messages = [
                v.message for v in violations if int(v.level) == level
            ]
            relaxations.append({
                "level": level,
                "label": RelaxLevel(level).label,
                "count": len(messages),
                "samples": messages[:3],
            })

        max_level = max((int(v.level) for v in violations), default=0)
        stats = {
            "total_offerings": len(offerings),
            "assigned": sum(1 for o in offerings if o.is_assigned),
            "unassigned": sum(1 for o in offerings if not o.is_assigned),
            "placeholder_professors": sum(
                1 for o in offerings if o.placeholder_professor
            ),
            "placeholder_rooms": sum(
                1 for o in offerings if o.placeholder_room
            ),
            "violations_count": len(violations),
            "violations_by_level": by_level,
            "max_level": max_level,
            "max_level_label": RelaxLevel(max_level).label,
            "relaxations": relaxations,
        }
        stats.update(classification)

        return violations, offerings, stats, max_level

    def run(self) -> ScheduleResult:
        self._start_time = time.time()
        self.progress = ProgressState()
        self.progress.phase = "init"
        self.progress.percent = 5.0
        self.progress.message = "آماده‌سازی"

        try:
            if not self.offerings:
                self.last_result = ScheduleResult(
                    ok=False,
                    error="هیچ ارائه‌ای برای چیدمان وجود ندارد",
                )
                self.progress.done = True
                self.progress.percent = 100.0
                self.progress.message = "بدون داده"
                self.progress.result = self.last_result
                return self.last_result

            if self._is_cancelled():
                raise _Cancelled()

            self.progress.phase = "search"
            self.progress.percent = 25.0
            self.progress.message = "جای‌گذاری کامل دروس"

            assignment, unplaced = self._place_offerings()

            if self._is_cancelled():
                raise _Cancelled()

            self.professor_assignment = {}
            self.room_assignment = {}
            self._assign_resources(assignment)

            self.progress.phase = "improve"
            self.progress.percent = 60.0
            self.progress.message = "بهبود ترجیحات و تداخل‌های دستی"

            assignment = self._improve(assignment)

            if self._is_cancelled():
                raise _Cancelled()

            self.progress.percent = 85.0
            self.progress.message = "تخصیص استاد و اتاق"
            self._assign_resources(assignment)

            self.progress.phase = "evaluate"
            self.progress.percent = 95.0
            self.progress.message = "ارزیابی نهایی"

            violations, offerings, stats, max_level = self._evaluate(assignment)

            ok = stats["unassigned"] == 0 and stats["hard_violations"] == 0

            error = None
            message = stats["status_label"]
            if not ok:
                if unplaced:
                    names = [
                        self.offerings[c].course_name or self.offerings[c].course_code
                        for c in unplaced[:8]
                    ]
                    error = (
                        "چیدمان کامل ممکن نیست — ظرفیت هفتگی برای این دروس کافی نیست: "
                        + "، ".join(names)
                    )
                elif stats["unassigned"] > 0:
                    error = "برخی دروس بدون زمان هستند"
                else:
                    error = "محدودیت سخت (تداخل هم‌رشته و هم‌ترم) نقض شده است"

            self.last_result = ScheduleResult(
                ok=ok,
                error=error,
                offerings={o.code: o for o in offerings},
                violations=violations,
                stats=stats,
                elapsed_sec=time.time() - self._start_time,
            )

            self.progress.done = True
            self.progress.percent = 100.0
            self.progress.message = message
            self.progress.result = self.last_result

            return self.last_result

        except _Cancelled:
            self.last_result = ScheduleResult(
                ok=False,
                error="عملیات چیدمان لغو شد",
            )
            self.progress.done = True
            self.progress.percent = 100.0
            self.progress.message = "لغو شد"
            self.progress.result = self.last_result
            return self.last_result

        except Exception as exc:
            _logger.exception("scheduler run failed")
            self.last_result = ScheduleResult(
                ok=False,
                error=f"{type(exc).__name__}: {exc}",
            )
            self.progress.done = True
            self.progress.percent = 100.0
            self.progress.message = "خطا در چیدمان"
            self.progress.result = self.last_result
            return self.last_result


def _run_engine_thread() -> None:
    global _engine
    try:
        if _engine is not None:
            _engine.run()
    except Exception:
        _logger.exception("engine thread failed")


def _ask_save_path(api, default_name: str) -> tuple[str | None, str | None]:
    if api is None:
        return None, "پنجره برنامه در دسترس نیست"
    fn = getattr(api, "_ask_save_path", None)
    if fn is None:
        return None, "گفت‌وگوی ذخیره فایل در دسترس نیست"
    try:
        path = fn(default_name, [("Excel", "*.xlsx")])
    except Exception as exc:
        return None, f"{type(exc).__name__}: {exc}"
    if not path:
        return None, None
    return str(path), None


def _ask_open_path(api) -> tuple[str | None, str | None]:
    if api is None:
        return None, "پنجره برنامه در دسترس نیست"
    fn = getattr(api, "_ask_open_path", None)
    if fn is None:
        return None, "گفت‌وگوی باز کردن فایل در دسترس نیست"
    try:
        path = fn([("Excel", "*.xlsx")])
    except Exception as exc:
        return None, f"{type(exc).__name__}: {exc}"
    if not path:
        return None, None
    return str(path), None


def _register_majors_commands(api, db):
    def cmd_list(payload):
        try:
            return {"ok": True, "items": db.list_majors()}
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def cmd_get(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد رشته الزامی است"}
        try:
            item = db.get_major(code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if item is None:
            return {"ok": False, "error": "رشته پیدا نشد"}
        return {"ok": True, "item": item}

    def cmd_create(payload):
        data = payload.get("data") or {}
        code = str(data.get("code") or "").strip()
        name = str(data.get("name") or "").strip()
        if not code:
            return {"ok": False, "error": "کد رشته الزامی است"}
        if not name:
            return {"ok": False, "error": "نام رشته الزامی است"}
        try:
            term_count = int(data.get("term_count") or 0)
        except (TypeError, ValueError):
            return {"ok": False, "error": "تعداد ترم معتبر نیست"}
        if term_count < 0:
            return {"ok": False, "error": "تعداد ترم نمی‌تواند منفی باشد"}
        try:
            existing = db.get_major(code)
            if existing is not None:
                return {"ok": False, "error": f"رشته‌ای با کد «{code}» از قبل وجود دارد"}
            item = db.create_major({
                "code": code,
                "name": name,
                "degree": str(data.get("degree") or ""),
                "term_count": term_count,
                "faculty_code": str(data.get("faculty_code") or ""),
                "province": str(data.get("province") or ""),
            })
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_update(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد رشته الزامی است"}
        data = payload.get("data") or {}
        update = {}
        if "name" in data:
            name = str(data["name"] or "").strip()
            if not name:
                return {"ok": False, "error": "نام رشته نمی‌تواند خالی باشد"}
            update["name"] = name
        if "degree" in data:
            update["degree"] = str(data["degree"] or "")
        if "term_count" in data:
            try:
                tc = int(data["term_count"])
            except (TypeError, ValueError):
                return {"ok": False, "error": "تعداد ترم معتبر نیست"}
            if tc < 0:
                return {"ok": False, "error": "تعداد ترم نمی‌تواند منفی باشد"}
            update["term_count"] = tc
        if "faculty_code" in data:
            update["faculty_code"] = str(data["faculty_code"] or "")
        if "province" in data:
            update["province"] = str(data["province"] or "")
        if not update:
            return {"ok": False, "error": "داده‌ای برای ویرایش ارائه نشد"}
        try:
            existing = db.get_major(code)
            if existing is None:
                return {"ok": False, "error": "رشته پیدا نشد"}
            item = db.update_major(code, update)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_delete(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد رشته الزامی است"}
        try:
            existing = db.get_major(code)
            if existing is None:
                return {"ok": False, "error": "رشته پیدا نشد"}
            ok = db.delete_major(code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if not ok:
            return {"ok": False, "error": "حذف انجام نشد"}
        return {"ok": True}

    def cmd_export(payload):
        path, error = _ask_save_path(api, "majors.xlsx")
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.export_majors_excel(path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def cmd_import(payload):
        path, error = _ask_open_path(api)
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.import_majors_excel(path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def cmd_template(payload):
        path, error = _ask_save_path(api, "majors_template.xlsx")
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.write_empty_template("majors", path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    api.register_command("majors.list", cmd_list)
    api.register_command("majors.get", cmd_get)
    api.register_command("majors.create", cmd_create)
    api.register_command("majors.update", cmd_update)
    api.register_command("majors.delete", cmd_delete)
    api.register_command("majors.export_excel", cmd_export)
    api.register_command("majors.import_excel", cmd_import)
    api.register_command("majors.template", cmd_template)


def _register_room_types_commands(api, db):
    def cmd_list(payload):
        try:
            items = db.list_room_types()
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        try:
            rooms = db.list_rooms()
        except Exception:
            rooms = []
        counts: dict[str, int] = {}
        for r in rooms:
            rt = r.get("room_type_code")
            if rt:
                counts[rt] = counts.get(rt, 0) + 1
        return {"ok": True, "items": items, "room_count": counts}

    def cmd_get(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد نوع اتاق الزامی است"}
        try:
            item = db.get_room_type(code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if item is None:
            return {"ok": False, "error": "نوع اتاق پیدا نشد"}
        return {"ok": True, "item": item}

    def cmd_create(payload):
        data = payload.get("data") or {}
        code = str(data.get("code") or "").strip()
        name = str(data.get("name") or "").strip()
        if not code:
            import random
            for _ in range(10000):
                code = str(random.randint(1000, 999999))
                if db.get_room_type(code) is None:
                    break
            else:
                return {"ok": False, "error": "تولید کد تصادفی ناموفق بود"}
        if not name:
            return {"ok": False, "error": "نام نوع اتاق الزامی است"}
        try:
            existing = db.get_room_type(code)
            if existing is not None:
                return {"ok": False, "error": f"نوع اتاقی با کد «{code}» از قبل وجود دارد"}
            item = db.create_room_type({
                "code": code,
                "name": name,
                "facilities": str(data.get("facilities") or ""),
            })
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_update(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد نوع اتاق الزامی است"}
        data = payload.get("data") or {}
        update = {}
        if "name" in data:
            name = str(data["name"] or "").strip()
            if not name:
                return {"ok": False, "error": "نام نوع اتاق نمی‌تواند خالی باشد"}
            update["name"] = name
        if "facilities" in data:
            update["facilities"] = str(data["facilities"] or "")
        if not update:
            return {"ok": False, "error": "داده‌ای برای ویرایش ارائه نشد"}
        try:
            existing = db.get_room_type(code)
            if existing is None:
                return {"ok": False, "error": "نوع اتاق پیدا نشد"}
            item = db.update_room_type(code, update)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_delete(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد نوع اتاق الزامی است"}
        try:
            existing = db.get_room_type(code)
            if existing is None:
                return {"ok": False, "error": "نوع اتاق پیدا نشد"}
            ok = db.delete_room_type(code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if not ok:
            return {"ok": False, "error": "حذف انجام نشد"}
        return {"ok": True}

    def cmd_export(payload):
        path, error = _ask_save_path(api, "room_types.xlsx")
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.export_room_types_excel(path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def cmd_import(payload):
        path, error = _ask_open_path(api)
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.import_room_types_excel(path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def cmd_template(payload):
        path, error = _ask_save_path(api, "room_types_template.xlsx")
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.write_empty_template("room_types", path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    api.register_command("room_types.list", cmd_list)
    api.register_command("room_types.get", cmd_get)
    api.register_command("room_types.create", cmd_create)
    api.register_command("room_types.update", cmd_update)
    api.register_command("room_types.delete", cmd_delete)
    api.register_command("room_types.export_excel", cmd_export)
    api.register_command("room_types.import_excel", cmd_import)
    api.register_command("room_types.template", cmd_template)


def _register_courses_commands(api, db):
    def cmd_list(payload):
        major_code = payload.get("major_code")
        term = payload.get("term")
        try:
            if major_code is not None:
                major_code = str(major_code).strip() or None
            if term is not None:
                try:
                    term = int(term)
                except (TypeError, ValueError):
                    return {"ok": False, "error": "ترم معتبر نیست"}
            items = db.list_courses(major_code=major_code, term=term)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "items": items}

    def cmd_get(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد درس الزامی است"}
        major_code = str(payload.get("major_code") or "").strip() or None
        try:
            item = db.get_course(code, major_code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if item is None:
            return {"ok": False, "error": "درس پیدا نشد"}
        return {"ok": True, "item": item}

    def _parse_course_extras(data):
        out = {}
        try:
            out["theory_hours"] = int(data.get("theory_hours", 0) or 0)
        except (TypeError, ValueError):
            out["theory_hours"] = 0
        try:
            out["practical_hours"] = int(data.get("practical_hours", 0) or 0)
        except (TypeError, ValueError):
            out["practical_hours"] = 0
        out["prerequisites"] = str(data.get("prerequisites") or "")
        out["prerequisite_codes"] = str(data.get("prerequisite_codes") or "")
        out["corequisites"] = str(data.get("corequisites") or "")
        out["corequisite_codes"] = str(data.get("corequisite_codes") or "")
        out["course_basket"] = str(data.get("course_basket") or "")
        out["non_same_term_basket"] = str(data.get("non_same_term_basket") or "")
        for key in ("min_term_passed", "min_units_passed", "suggested_term"):
            try:
                value = int(data.get(key, 0) or 0)
            except (TypeError, ValueError):
                value = 0
            out[key] = max(0, value)
        try:
            opt = int(data.get("is_optional", 0) or 0)
        except (TypeError, ValueError):
            opt = 0
        if opt not in (0, 1):
            opt = 0
        if str(data.get("course_type") or "").strip() == "اختیاری":
            opt = 1
        out["is_optional"] = opt
        return out

    def cmd_create(payload):
        data = payload.get("data") or {}
        code = str(data.get("code") or "").strip()
        name = str(data.get("name") or "").strip()
        major_code = str(data.get("major_code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد درس الزامی است"}
        if not name:
            return {"ok": False, "error": "نام درس الزامی است"}
        if not major_code:
            return {"ok": False, "error": "انتخاب رشته الزامی است"}
        try:
            term = int(data.get("term") or 1)
            theory = int(data.get("theory_units") or 0)
            practical = int(data.get("practical_units") or 0)
            session = int(data.get("session_minutes") or 0)
        except (TypeError, ValueError):
            return {"ok": False, "error": "مقادیر عددی معتبر نیستند"}
        if term < 1:
            return {"ok": False, "error": "ترم باید حداقل ۱ باشد"}
        if theory < 0 or practical < 0:
            return {"ok": False, "error": "واحدها نمی‌توانند منفی باشند"}
        if session < 0:
            return {"ok": False, "error": "مدت جلسه نمی‌تواند منفی باشد"}
        if session > 0 and session % 30 != 0:
            return {"ok": False, "error": "مدت جلسه باید مضرب ۳۰ دقیقه باشد"}
        room_type_code = str(data.get("room_type_code") or "").strip() or None
        extras = _parse_course_extras(data)
        try:
            existing = db.get_course(code, major_code)
            if existing is not None:
                return {
                    "ok": False,
                    "error": f"درسی با کد «{code}» در رشته «{major_code}» از قبل وجود دارد",
                }
            item = db.create_course({
                "code": code,
                "name": name,
                "major_code": major_code,
                "theory_units": theory,
                "practical_units": practical,
                "session_minutes": session,
                "term": term,
                "course_type": str(data.get("course_type") or ""),
                "room_type_code": room_type_code,
                "theory_hours": extras["theory_hours"],
                "practical_hours": extras["practical_hours"],
                "is_optional": extras["is_optional"],
                "prerequisites": extras["prerequisites"],
                "prerequisite_codes": extras["prerequisite_codes"],
                "corequisites": extras["corequisites"],
                "corequisite_codes": extras["corequisite_codes"],
                "min_term_passed": extras["min_term_passed"],
                "min_units_passed": extras["min_units_passed"],
                "course_basket": extras["course_basket"],
                "non_same_term_basket": extras["non_same_term_basket"],
                "suggested_term": extras["suggested_term"],
            })
        except ValueError as exc:
            return {"ok": False, "error": str(exc)}
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_update(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد درس الزامی است"}
        data = payload.get("data") or {}
        update = {}
        if "name" in data:
            name = str(data["name"] or "").strip()
            if not name:
                return {"ok": False, "error": "نام درس نمی‌تواند خالی باشد"}
            update["name"] = name
        if "major_code" in data:
            mc = str(data["major_code"] or "").strip()
            if not mc:
                return {"ok": False, "error": "رشته نمی‌تواند خالی باشد"}
            update["major_code"] = mc
        if "term" in data:
            try:
                v = int(data["term"])
            except (TypeError, ValueError):
                return {"ok": False, "error": "ترم معتبر نیست"}
            if v < 1:
                return {"ok": False, "error": "ترم باید حداقل ۱ باشد"}
            update["term"] = v
        if "theory_units" in data:
            try:
                v = int(data["theory_units"])
            except (TypeError, ValueError):
                return {"ok": False, "error": "واحد نظری معتبر نیست"}
            if v < 0:
                return {"ok": False, "error": "واحد نظری منفی مجاز نیست"}
            update["theory_units"] = v
        if "practical_units" in data:
            try:
                v = int(data["practical_units"])
            except (TypeError, ValueError):
                return {"ok": False, "error": "واحد عملی معتبر نیست"}
            if v < 0:
                return {"ok": False, "error": "واحد عملی منفی مجاز نیست"}
            update["practical_units"] = v
        if "session_minutes" in data:
            try:
                v = int(data["session_minutes"])
            except (TypeError, ValueError):
                return {"ok": False, "error": "مدت جلسه معتبر نیست"}
            if v < 0:
                return {"ok": False, "error": "مدت جلسه نمی‌تواند منفی باشد"}
            if v > 0 and v % 30 != 0:
                return {"ok": False, "error": "مدت جلسه باید مضرب ۳۰ دقیقه باشد"}
            update["session_minutes"] = v
        if "course_type" in data:
            update["course_type"] = str(data["course_type"] or "")
            if str(data["course_type"] or "").strip() == "اختیاری":
                update["is_optional"] = 1
        if "room_type_code" in data:
            v = str(data["room_type_code"] or "").strip()
            update["room_type_code"] = v or None
        if "theory_hours" in data:
            try:
                update["theory_hours"] = int(data["theory_hours"] or 0)
            except (TypeError, ValueError):
                update["theory_hours"] = 0
        if "practical_hours" in data:
            try:
                update["practical_hours"] = int(data["practical_hours"] or 0)
            except (TypeError, ValueError):
                update["practical_hours"] = 0
        if "is_optional" in data:
            try:
                opt = int(data["is_optional"])
            except (TypeError, ValueError):
                opt = 0
            if opt not in (0, 1):
                opt = 0
            update["is_optional"] = opt
        if "prerequisites" in data:
            update["prerequisites"] = str(data["prerequisites"] or "")
        if "prerequisite_codes" in data:
            update["prerequisite_codes"] = str(data["prerequisite_codes"] or "")
        if "corequisites" in data:
            update["corequisites"] = str(data["corequisites"] or "")
        if "corequisite_codes" in data:
            update["corequisite_codes"] = str(data["corequisite_codes"] or "")
        if "course_basket" in data:
            update["course_basket"] = str(data["course_basket"] or "")
        if "non_same_term_basket" in data:
            update["non_same_term_basket"] = str(data["non_same_term_basket"] or "")
        for key in ("min_term_passed", "min_units_passed", "suggested_term"):
            if key in data:
                try:
                    value = int(data[key] or 0)
                except (TypeError, ValueError):
                    value = 0
                update[key] = max(0, value)
        if not update:
            return {"ok": False, "error": "داده‌ای برای ویرایش ارائه نشد"}
        lookup_major = str(payload.get("major_code") or "").strip() or None
        try:
            existing = db.get_course(code, lookup_major)
            if existing is None:
                return {"ok": False, "error": "درس پیدا نشد"}
            item = db.update_course(code, update, lookup_major)
        except ValueError as exc:
            return {"ok": False, "error": str(exc)}
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_delete(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد درس الزامی است"}
        try:
            major_code = str(payload.get("major_code") or "").strip() or None
            existing = db.get_course(code, major_code)
            if existing is None:
                return {"ok": False, "error": "درس پیدا نشد"}
            ok = db.delete_course(code, major_code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if not ok:
            return {"ok": False, "error": "حذف انجام نشد"}
        return {"ok": True}

    def cmd_export(payload):
        path, error = _ask_save_path(api, "courses.xlsx")
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        major_code = str(payload.get("major_code") or "").strip() or None
        try:
            return db.export_courses_excel(path, major_code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def cmd_import(payload):
        path, error = _ask_open_path(api)
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        major_code = str(payload.get("major_code") or "").strip() or None
        try:
            return db.import_courses_excel(path, major_code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def cmd_template(payload):
        path, error = _ask_save_path(api, "courses_template.xlsx")
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.write_empty_template("courses", path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    api.register_command("courses.list", cmd_list)
    api.register_command("courses.get", cmd_get)
    api.register_command("courses.create", cmd_create)
    api.register_command("courses.update", cmd_update)
    api.register_command("courses.delete", cmd_delete)
    api.register_command("courses.export_excel", cmd_export)
    api.register_command("courses.import_excel", cmd_import)
    api.register_command("courses.template", cmd_template)


def _register_professors_commands(api, db):
    def cmd_list(payload):
        try:
            professors = db.list_professors()
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        for p in professors:
            try:
                codes = [
                    r["course_code"]
                    for r in db.list_professor_courses(professor_code=p["code"])
                ]
                p["course_codes"] = codes
                p["course_count"] = len(codes)
                p["major_codes"] = db.list_professor_majors(p["code"])
                p["free_times_count"] = len(
                    db.list_professor_free_times(p["code"])
                )
            except Exception:
                p["course_codes"] = []
                p["course_count"] = 0
                p["major_codes"] = []
                p["free_times_count"] = 0
        return {"ok": True, "items": professors}

    def cmd_get(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد استاد الزامی است"}
        try:
            item = db.get_professor(code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if item is None:
            return {"ok": False, "error": "استاد پیدا نشد"}
        try:
            item["course_codes"] = [
                r["course_code"]
                for r in db.list_professor_courses(professor_code=code)
            ]
            item["major_codes"] = db.list_professor_majors(code)
            item["free_times"] = db.list_professor_free_times(code)
        except Exception:
            item["course_codes"] = []
            item["major_codes"] = []
            item["free_times"] = []
        return {"ok": True, "item": item}

    def cmd_create(payload):
        data = payload.get("data") or {}
        code = str(data.get("code") or "").strip()
        name = str(data.get("name") or "").strip()
        if not code:
            import random
            for _ in range(10000):
                code = str(random.randint(1000, 999999))
                if db.get_professor(code) is None:
                    break
            else:
                return {"ok": False, "error": "تولید کد تصادفی ناموفق بود"}
        if not name:
            return {"ok": False, "error": "نام استاد الزامی است"}
        try:
            existing = db.get_professor(code)
            if existing is not None:
                return {"ok": False, "error": f"استادی با کد «{code}» از قبل وجود دارد"}
            item = db.create_professor({
                "code": code,
                "name": name,
                "national_id": str(data.get("national_id") or ""),
                "phone": str(data.get("phone") or ""),
                "degree": str(data.get("degree") or ""),
                "collaboration_type": str(
                    data.get("collaboration_type") or ""
                ),
            })
            if isinstance(data.get("major_codes"), list):
                item["major_codes"] = db.set_professor_majors(
                    code, data.get("major_codes") or []
                )
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_update(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد استاد الزامی است"}
        data = payload.get("data") or {}
        update = {}
        if "name" in data:
            name = str(data["name"] or "").strip()
            if not name:
                return {"ok": False, "error": "نام استاد نمی‌تواند خالی باشد"}
            update["name"] = name
        for key in ("national_id", "phone", "degree", "collaboration_type"):
            if key in data:
                update[key] = str(data[key] or "")
        if not update and not isinstance(data.get("major_codes"), list):
            return {"ok": False, "error": "داده‌ای برای ویرایش ارائه نشد"}
        try:
            existing = db.get_professor(code)
            if existing is None:
                return {"ok": False, "error": "استاد پیدا نشد"}
            item = db.update_professor(code, update) if update else existing
            if isinstance(data.get("major_codes"), list):
                item["major_codes"] = db.set_professor_majors(
                    code, data.get("major_codes") or []
                )
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_delete(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد استاد الزامی است"}
        try:
            existing = db.get_professor(code)
            if existing is None:
                return {"ok": False, "error": "استاد پیدا نشد"}
            ok = db.delete_professor(code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if not ok:
            return {"ok": False, "error": "حذف انجام نشد"}
        return {"ok": True}

    def cmd_export(payload):
        code = str(payload.get("code") or "").strip() or None
        if code:
            try:
                if db.get_professor(code) is None:
                    return {"ok": False, "error": "استاد پیدا نشد"}
            except Exception as exc:
                return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        filename = f"professor_{code}.xlsx" if code else "professors.xlsx"
        path, error = _ask_save_path(api, filename)
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.export_professors_excel(
                path, [code] if code else None
            )
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def cmd_import(payload):
        path, error = _ask_open_path(api)
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.import_professors_excel(path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def cmd_template(payload):
        path, error = _ask_save_path(api, "professors_template.xlsx")
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.write_empty_template("professors", path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    api.register_command("professors.list", cmd_list)
    api.register_command("professors.get", cmd_get)
    api.register_command("professors.create", cmd_create)
    api.register_command("professors.update", cmd_update)
    api.register_command("professors.delete", cmd_delete)
    api.register_command("professors.export_excel", cmd_export)
    api.register_command("professors.import_excel", cmd_import)
    api.register_command("professors.template", cmd_template)


def _register_professor_courses_commands(api, db):
    def cmd_list(payload):
        professor_code = str(payload.get("professor_code") or "").strip() or None
        course_code = str(payload.get("course_code") or "").strip() or None
        try:
            items = db.list_professor_courses(
                professor_code=professor_code, course_code=course_code
            )
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "items": items}

    def cmd_set(payload):
        professor_code = str(payload.get("professor_code") or "").strip()
        if not professor_code:
            return {"ok": False, "error": "کد استاد الزامی است"}
        raw = payload.get("course_codes") or []
        if not isinstance(raw, list):
            return {"ok": False, "error": "لیست دروس معتبر نیست"}
        codes: list[str] = []
        for c in raw:
            cc = str(c or "").strip()
            if cc and cc not in codes:
                codes.append(cc)
        try:
            if db.get_professor(professor_code) is None:
                return {"ok": False, "error": "استاد پیدا نشد"}
            user = getattr(api, "current_user", None) or {}
            if user.get("role") == "group_manager":
                own = set(user.get("major_codes") or [])
                major_by_course = db.course_major_map()
                locked = [
                    r["course_code"]
                    for r in db.list_professor_courses(
                        professor_code=professor_code
                    )
                    if major_by_course.get(r["course_code"]) not in own
                ]
                codes = locked + [
                    c for c in codes if major_by_course.get(c) in own
                ]
            db.set_professor_courses(professor_code, codes)
            actual = [
                r["course_code"]
                for r in db.list_professor_courses(professor_code=professor_code)
            ]
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "course_codes": actual}

    api.register_command("professor_courses.list", cmd_list)
    api.register_command("professor_courses.set", cmd_set)


def _register_professor_majors_commands(api, db):
    def cmd_list(payload):
        professor_code = str(payload.get("professor_code") or "").strip()
        if not professor_code:
            return {"ok": False, "error": "کد استاد الزامی است"}
        try:
            items = db.list_professor_majors(professor_code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "items": items}

    def cmd_set(payload):
        professor_code = str(payload.get("professor_code") or "").strip()
        if not professor_code:
            return {"ok": False, "error": "کد استاد الزامی است"}
        raw = payload.get("major_codes") or []
        if not isinstance(raw, list):
            return {"ok": False, "error": "لیست رشته‌ها معتبر نیست"}
        try:
            if db.get_professor(professor_code) is None:
                return {"ok": False, "error": "استاد پیدا نشد"}
            majors = db.set_professor_majors(professor_code, raw)
            courses = [
                r["course_code"]
                for r in db.list_professor_courses(professor_code=professor_code)
            ]
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "major_codes": majors, "course_codes": courses}

    api.register_command("professor_majors.list", cmd_list)
    api.register_command("professor_majors.set", cmd_set)


def _register_professor_free_times_commands(api, db):
    def cmd_list(payload):
        professor_code = str(payload.get("professor_code") or "").strip()
        if not professor_code:
            return {"ok": False, "error": "کد استاد الزامی است"}
        try:
            items = db.list_professor_free_times(professor_code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "items": items}

    def cmd_add(payload):
        professor_code = str(payload.get("professor_code") or "").strip()
        if not professor_code:
            return {"ok": False, "error": "کد استاد الزامی است"}
        try:
            day = int(payload.get("day"))
        except (TypeError, ValueError):
            return {"ok": False, "error": "روز معتبر نیست"}
        if not (0 <= day <= 5):
            return {"ok": False, "error": "روز باید بین ۰ تا ۵ باشد"}
        start = str(payload.get("start") or "").strip()
        end = str(payload.get("end") or "").strip()
        if not start or not end:
            return {"ok": False, "error": "زمان شروع و پایان الزامی است"}
        try:
            if db.get_professor(professor_code) is None:
                return {"ok": False, "error": "استاد پیدا نشد"}
            before = len(db.list_professor_free_times(professor_code))
            db.add_professor_free_time(professor_code, day, start, end)
            items = db.list_professor_free_times(professor_code)
            added = len(items) > before
        except ValueError as exc:
            return {"ok": False, "error": str(exc)}
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "items": items, "added": added}

    def cmd_delete(payload):
        try:
            relation_id = int(payload.get("id"))
        except (TypeError, ValueError):
            return {"ok": False, "error": "شناسه معتبر نیست"}
        try:
            ok = db.delete_professor_free_time(relation_id)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if not ok:
            return {"ok": False, "error": "بازه پیدا نشد"}
        return {"ok": True}

    api.register_command("professor_free_times.list", cmd_list)
    api.register_command("professor_free_times.add", cmd_add)
    api.register_command("professor_free_times.delete", cmd_delete)


def _register_faculties_commands(api, db):
    def cmd_list(payload):
        try:
            items = db.list_faculties()
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        try:
            buildings = db.list_buildings()
        except Exception:
            buildings = []
        counts: dict[str, int] = {}
        for b in buildings:
            fc = b.get("faculty_code") or ""
            counts[fc] = counts.get(fc, 0) + 1
        return {"ok": True, "items": items, "building_count": counts}

    def cmd_get(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد دانشکده الزامی است"}
        try:
            item = db.get_faculty(code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if item is None:
            return {"ok": False, "error": "دانشکده پیدا نشد"}
        return {"ok": True, "item": item}

    def cmd_create(payload):
        data = payload.get("data") or {}
        code = str(data.get("code") or "").strip()
        name = str(data.get("name") or "").strip()
        if not code:
            return {"ok": False, "error": "کد دانشکده الزامی است"}
        if not name:
            return {"ok": False, "error": "نام دانشکده الزامی است"}
        try:
            existing = db.get_faculty(code)
            if existing is not None:
                return {"ok": False, "error": f"دانشکده‌ای با کد «{code}» از قبل وجود دارد"}
            item = db.create_faculty({
                "code": code,
                "name": name,
                "location": str(data.get("location") or ""),
            })
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_update(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد دانشکده الزامی است"}
        data = payload.get("data") or {}
        update = {}
        if "name" in data:
            name = str(data["name"] or "").strip()
            if not name:
                return {"ok": False, "error": "نام دانشکده نمی‌تواند خالی باشد"}
            update["name"] = name
        if "location" in data:
            update["location"] = str(data["location"] or "")
        if not update:
            return {"ok": False, "error": "داده‌ای برای ویرایش ارائه نشد"}
        try:
            existing = db.get_faculty(code)
            if existing is None:
                return {"ok": False, "error": "دانشکده پیدا نشد"}
            item = db.update_faculty(code, update)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_delete(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد دانشکده الزامی است"}
        try:
            existing = db.get_faculty(code)
            if existing is None:
                return {"ok": False, "error": "دانشکده پیدا نشد"}
            ok = db.delete_faculty(code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if not ok:
            return {"ok": False, "error": "حذف انجام نشد"}
        return {"ok": True}

    def cmd_export(payload):
        path, error = _ask_save_path(api, "faculties.xlsx")
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.export_faculties_excel(path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def cmd_import(payload):
        path, error = _ask_open_path(api)
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.import_faculties_excel(path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def cmd_template(payload):
        path, error = _ask_save_path(api, "faculties_template.xlsx")
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.write_empty_template("faculties", path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    api.register_command("faculties.list", cmd_list)
    api.register_command("faculties.get", cmd_get)
    api.register_command("faculties.create", cmd_create)
    api.register_command("faculties.update", cmd_update)
    api.register_command("faculties.delete", cmd_delete)
    api.register_command("faculties.export_excel", cmd_export)
    api.register_command("faculties.import_excel", cmd_import)
    api.register_command("faculties.template", cmd_template)


def _register_buildings_commands(api, db):
    def cmd_list(payload):
        faculty_code = str(payload.get("faculty_code") or "").strip() or None
        try:
            items = db.list_buildings(faculty_code=faculty_code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        try:
            rooms = db.list_rooms()
        except Exception:
            rooms = []
        counts: dict[str, int] = {}
        for r in rooms:
            bc = r.get("building_code") or ""
            counts[bc] = counts.get(bc, 0) + 1
        return {"ok": True, "items": items, "room_count": counts}

    def cmd_get(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد ساختمان الزامی است"}
        try:
            item = db.get_building(code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if item is None:
            return {"ok": False, "error": "ساختمان پیدا نشد"}
        return {"ok": True, "item": item}

    def cmd_create(payload):
        data = payload.get("data") or {}
        code = str(data.get("code") or "").strip()
        name = str(data.get("name") or "").strip()
        faculty_code = str(data.get("faculty_code") or "").strip()
        if not code:
            import random
            for _ in range(10000):
                code = str(random.randint(1000, 999999))
                if db.get_building(code) is None:
                    break
            else:
                return {"ok": False, "error": "تولید کد تصادفی ناموفق بود"}
        if not name:
            return {"ok": False, "error": "نام ساختمان الزامی است"}
        if not faculty_code:
            return {"ok": False, "error": "انتخاب دانشکده الزامی است"}
        try:
            if db.get_faculty(faculty_code) is None:
                return {"ok": False, "error": f"دانشکده «{faculty_code}» وجود ندارد"}
            existing = db.get_building(code)
            if existing is not None:
                return {"ok": False, "error": f"ساختمانی با کد «{code}» از قبل وجود دارد"}
            item = db.create_building({
                "code": code,
                "name": name,
                "faculty_code": faculty_code,
            })
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_update(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد ساختمان الزامی است"}
        data = payload.get("data") or {}
        update = {}
        if "name" in data:
            name = str(data["name"] or "").strip()
            if not name:
                return {"ok": False, "error": "نام ساختمان نمی‌تواند خالی باشد"}
            update["name"] = name
        if "faculty_code" in data:
            fc = str(data["faculty_code"] or "").strip()
            if not fc:
                return {"ok": False, "error": "دانشکده نمی‌تواند خالی باشد"}
            update["faculty_code"] = fc
        if not update:
            return {"ok": False, "error": "داده‌ای برای ویرایش ارائه نشد"}
        try:
            existing = db.get_building(code)
            if existing is None:
                return {"ok": False, "error": "ساختمان پیدا نشد"}
            if "faculty_code" in update and db.get_faculty(
                update["faculty_code"]
            ) is None:
                return {"ok": False, "error": f"دانشکده «{update['faculty_code']}» وجود ندارد"}
            item = db.update_building(code, update)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_delete(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد ساختمان الزامی است"}
        try:
            existing = db.get_building(code)
            if existing is None:
                return {"ok": False, "error": "ساختمان پیدا نشد"}
            ok = db.delete_building(code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if not ok:
            return {"ok": False, "error": "حذف انجام نشد"}
        return {"ok": True}

    def cmd_export(payload):
        path, error = _ask_save_path(api, "buildings.xlsx")
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.export_buildings_excel(path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def cmd_import(payload):
        path, error = _ask_open_path(api)
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.import_buildings_excel(path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def cmd_template(payload):
        path, error = _ask_save_path(api, "buildings_template.xlsx")
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.write_empty_template("buildings", path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    api.register_command("buildings.list", cmd_list)
    api.register_command("buildings.get", cmd_get)
    api.register_command("buildings.create", cmd_create)
    api.register_command("buildings.update", cmd_update)
    api.register_command("buildings.delete", cmd_delete)
    api.register_command("buildings.export_excel", cmd_export)
    api.register_command("buildings.import_excel", cmd_import)
    api.register_command("buildings.template", cmd_template)


def _register_rooms_commands(api, db):
    def cmd_list(payload):
        building_code = str(payload.get("building_code") or "").strip() or None
        try:
            items = db.list_rooms(building_code=building_code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        counts: dict[str, int] = {}
        for r in items:
            try:
                counts[r["code"]] = len(db.list_room_free_times(r["code"]))
            except Exception:
                counts[r["code"]] = 0
        return {"ok": True, "items": items, "free_times_count": counts}

    def cmd_get(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد اتاق الزامی است"}
        try:
            item = db.get_room(code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if item is None:
            return {"ok": False, "error": "اتاق پیدا نشد"}
        try:
            item["free_times"] = db.list_room_free_times(code)
        except Exception:
            item["free_times"] = []
        return {"ok": True, "item": item}

    def cmd_create(payload):
        data = payload.get("data") or {}
        code = str(data.get("code") or "").strip()
        building_code = str(data.get("building_code") or "").strip()
        if not code:
            import random
            for _ in range(10000):
                code = str(random.randint(1000, 999999))
                if db.get_room(code) is None:
                    break
            else:
                return {"ok": False, "error": "تولید کد تصادفی ناموفق بود"}
        if not building_code:
            return {"ok": False, "error": "انتخاب ساختمان الزامی است"}
        room_type_code = str(data.get("room_type_code") or "").strip() or None
        try:
            if db.get_building(building_code) is None:
                return {"ok": False, "error": f"ساختمان «{building_code}» وجود ندارد"}
            if room_type_code and db.get_room_type(room_type_code) is None:
                return {"ok": False, "error": f"نوع اتاق «{room_type_code}» وجود ندارد"}
            existing = db.get_room(code)
            if existing is not None:
                return {"ok": False, "error": f"اتاقی با کد «{code}» از قبل وجود دارد"}
            item = db.create_room({
                "code": code,
                "building_code": building_code,
                "room_type_code": room_type_code,
            })
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_update(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد اتاق الزامی است"}
        data = payload.get("data") or {}
        update = {}
        if "building_code" in data:
            bc = str(data["building_code"] or "").strip()
            if not bc:
                return {"ok": False, "error": "ساختمان نمی‌تواند خالی باشد"}
            update["building_code"] = bc
        if "room_type_code" in data:
            rt = str(data["room_type_code"] or "").strip()
            update["room_type_code"] = rt or None
        if not update:
            return {"ok": False, "error": "داده‌ای برای ویرایش ارائه نشد"}
        try:
            existing = db.get_room(code)
            if existing is None:
                return {"ok": False, "error": "اتاق پیدا نشد"}
            if "building_code" in update and db.get_building(
                update["building_code"]
            ) is None:
                return {"ok": False, "error": f"ساختمان «{update['building_code']}» وجود ندارد"}
            if update.get("room_type_code") and db.get_room_type(
                update["room_type_code"]
            ) is None:
                return {"ok": False, "error": f"نوع اتاق «{update['room_type_code']}» وجود ندارد"}
            item = db.update_room(code, update)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_delete(payload):
        code = str(payload.get("code") or "").strip()
        if not code:
            return {"ok": False, "error": "کد اتاق الزامی است"}
        try:
            existing = db.get_room(code)
            if existing is None:
                return {"ok": False, "error": "اتاق پیدا نشد"}
            ok = db.delete_room(code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if not ok:
            return {"ok": False, "error": "حذف انجام نشد"}
        return {"ok": True}

    def cmd_export(payload):
        path, error = _ask_save_path(api, "rooms.xlsx")
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.export_rooms_excel(path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def cmd_import(payload):
        path, error = _ask_open_path(api)
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.import_rooms_excel(path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def cmd_template(payload):
        path, error = _ask_save_path(api, "rooms_template.xlsx")
        if error:
            return {"ok": False, "error": error}
        if not path:
            return {"ok": False, "error": "cancelled"}
        try:
            return db.write_empty_template("rooms", path)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    api.register_command("rooms.list", cmd_list)
    api.register_command("rooms.get", cmd_get)
    api.register_command("rooms.create", cmd_create)
    api.register_command("rooms.update", cmd_update)
    api.register_command("rooms.delete", cmd_delete)
    api.register_command("rooms.export_excel", cmd_export)
    api.register_command("rooms.import_excel", cmd_import)
    api.register_command("rooms.template", cmd_template)


def _register_room_free_times_commands(api, db):
    def cmd_list(payload):
        room_code = str(payload.get("room_code") or "").strip()
        if not room_code:
            return {"ok": False, "error": "کد اتاق الزامی است"}
        try:
            items = db.list_room_free_times(room_code)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "items": items}

    def cmd_add(payload):
        room_code = str(payload.get("room_code") or "").strip()
        if not room_code:
            return {"ok": False, "error": "کد اتاق الزامی است"}
        try:
            day = int(payload.get("day"))
        except (TypeError, ValueError):
            return {"ok": False, "error": "روز معتبر نیست"}
        if not (0 <= day <= 5):
            return {"ok": False, "error": "روز باید بین ۰ تا ۵ باشد"}
        start = str(payload.get("start") or "").strip()
        end = str(payload.get("end") or "").strip()
        if not start or not end:
            return {"ok": False, "error": "زمان شروع و پایان الزامی است"}
        try:
            if db.get_room(room_code) is None:
                return {"ok": False, "error": "اتاق پیدا نشد"}
            before = len(db.list_room_free_times(room_code))
            db.add_room_free_time(room_code, day, start, end)
            items = db.list_room_free_times(room_code)
            added = len(items) > before
        except ValueError as exc:
            return {"ok": False, "error": str(exc)}
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "items": items, "added": added}

    def cmd_delete(payload):
        try:
            relation_id = int(payload.get("id"))
        except (TypeError, ValueError):
            return {"ok": False, "error": "شناسه معتبر نیست"}
        try:
            ok = db.delete_room_free_time(relation_id)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if not ok:
            return {"ok": False, "error": "بازه پیدا نشد"}
        return {"ok": True}

    api.register_command("room_free_times.list", cmd_list)
    api.register_command("room_free_times.add", cmd_add)
    api.register_command("room_free_times.delete", cmd_delete)


def _register_course_setups_commands(api, db):
    def cmd_list(payload):
        major_code = payload.get("major_code")
        term = payload.get("term")
        try:
            if major_code is not None:
                major_code = str(major_code).strip() or None
            if term is not None:
                try:
                    term = int(term)
                except (TypeError, ValueError):
                    return {"ok": False, "error": "ترم معتبر نیست"}
            items = db.list_course_setups(major_code=major_code, term=term)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "items": items}

    def cmd_upsert(payload):
        data = payload.get("data") or payload
        course_code = str(data.get("course_code") or "").strip()
        major_code = str(data.get("major_code") or "").strip()
        if not course_code:
            return {"ok": False, "error": "کد درس الزامی است"}
        if not major_code:
            return {"ok": False, "error": "کد رشته الزامی است"}
        try:
            term = int(data.get("term"))
        except (TypeError, ValueError):
            return {"ok": False, "error": "ترم معتبر نیست"}
        try:
            num = int(data.get("num_offerings", 1))
        except (TypeError, ValueError):
            return {"ok": False, "error": "تعداد ارائه معتبر نیست"}
        if num < 0:
            return {"ok": False, "error": "تعداد ارائه نمی‌تواند منفی باشد"}
        parallel = data.get("parallel_with", []) or []
        if not isinstance(parallel, list):
            return {"ok": False, "error": "parallel_with باید لیست باشد"}
        try:
            item = db.upsert_course_setup({
                "course_code": course_code,
                "major_code": major_code,
                "term": term,
                "num_offerings": num,
                "parallel_with": [str(x) for x in parallel],
            })
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_delete(payload):
        course_code = str(payload.get("course_code") or "").strip()
        major_code = str(payload.get("major_code") or "").strip()
        if not course_code or not major_code:
            return {"ok": False, "error": "کد درس و کد رشته الزامی هستند"}
        try:
            term = int(payload.get("term"))
        except (TypeError, ValueError):
            return {"ok": False, "error": "ترم معتبر نیست"}
        try:
            ok = db.delete_course_setup(course_code, major_code, term)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if not ok:
            return {"ok": False, "error": "تنظیم یافت نشد"}
        return {"ok": True}

    def cmd_replace(payload):
        items = payload.get("items") or []
        if not isinstance(items, list):
            return {"ok": False, "error": "لیست items معتبر نیست"}
        try:
            count = db.replace_course_setups(items)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "count": count}

    api.register_command("course_setups.list", cmd_list)
    api.register_command("course_setups.upsert", cmd_upsert)
    api.register_command("course_setups.delete", cmd_delete)
    api.register_command("course_setups.replace", cmd_replace)


def shutdown_engine(timeout: float = 5.0) -> None:
    global _engine, _engine_thread
    with _engine_lock:
        engine = _engine
        thread = _engine_thread
    if engine is not None:
        try:
            engine.cancel()
        except Exception:
            _logger.debug("engine cancel failed", exc_info=True)
    if thread is not None and thread.is_alive():
        thread.join(timeout)
    with _engine_lock:
        _engine_thread = None


def _register_auth_commands(api, db):
    def cmd_login(payload):
        username = str(payload.get("username") or "").strip()
        password = str(payload.get("password") or "")
        if not username or not password:
            return {"ok": False, "error": "نام کاربری و رمز عبور الزامی است"}
        try:
            user = db.authenticate(username, password)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if user is None:
            return {"ok": False, "error": "نام کاربری یا رمز عبور اشتباه است"}
        api.current_user = user
        return {"ok": True, "user": user, "permissions": permissions_for(user)}

    def cmd_logout(payload):
        api.current_user = None
        return {"ok": True}

    def cmd_me(payload):
        user = getattr(api, "current_user", None)
        if not user:
            return {"ok": False, "error": "وارد نشده‌اید", "auth_required": True}
        return {"ok": True, "user": user, "permissions": permissions_for(user)}

    api.register_command("auth.login", cmd_login)
    api.register_command("auth.logout", cmd_logout)
    api.register_command("auth.me", cmd_me)


def _register_users_commands(api, db):
    def cmd_list(payload):
        try:
            items = db.list_users()
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        for item in items:
            try:
                import json as _json
                item["major_codes"] = _json.loads(item.get("major_codes") or "[]")
            except Exception:
                item["major_codes"] = []
        return {"ok": True, "items": items}

    def cmd_create(payload):
        data = payload.get("data") or {}
        try:
            item = db.create_user(data)
        except Exception as exc:
            return {"ok": False, "error": str(exc) if isinstance(exc, ValueError)
                    else f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_update(payload):
        username = str(payload.get("username") or "").strip()
        data = payload.get("data") or {}
        if not username:
            return {"ok": False, "error": "نام کاربری الزامی است"}
        if username == "admin" and data.get("role") and data.get("role") != "admin":
            return {"ok": False, "error": "نقش کاربر admin قابل تغییر نیست"}
        try:
            item = db.update_user(username, data)
        except Exception as exc:
            return {"ok": False, "error": str(exc) if isinstance(exc, ValueError)
                    else f"{type(exc).__name__}: {exc}"}
        return {"ok": True, "item": item}

    def cmd_delete(payload):
        username = str(payload.get("username") or "").strip()
        if not username:
            return {"ok": False, "error": "نام کاربری الزامی است"}
        try:
            ok = db.delete_user(username)
        except Exception as exc:
            return {"ok": False, "error": str(exc) if isinstance(exc, ValueError)
                    else f"{type(exc).__name__}: {exc}"}
        if not ok:
            return {"ok": False, "error": "کاربر پیدا نشد"}
        return {"ok": True}

    api.register_command("users.list", cmd_list)
    api.register_command("users.create", cmd_create)
    api.register_command("users.update", cmd_update)
    api.register_command("users.delete", cmd_delete)


ROLE_LABELS = {
    "admin": "مدیر کل",
    "group_manager": "مدیر گروه",
    "facility_manager": "مسئول برگزاری",
    "reporter": "گزارش گیرنده",
}

# commands that only admin may call
_ADMIN_COMMANDS = {
    "course_setups.upsert", "course_setups.delete", "course_setups.replace",
    "schedule.start", "schedule.save_snapshot", "schedule.delete_snapshot",
}
_GROUP_MANAGER_COMMANDS = {
    "professors.create", "professors.update", "professors.delete",
    "professors.import_excel",
    "professor_courses.set", "professor_majors.set",
    "professor_free_times.add", "professor_free_times.delete",
    "majors.update",
}
_FACILITY_COMMANDS = {
    "buildings.create", "buildings.update", "buildings.delete",
    "buildings.import_excel",
    "rooms.create", "rooms.update", "rooms.delete", "rooms.import_excel",
    "room_types.create", "room_types.update", "room_types.delete",
    "room_types.import_excel",
    "room_free_times.add", "room_free_times.delete",
}


def permissions_for(user: dict | None) -> dict:
    role = (user or {}).get("role", "")
    perms = {
        "role": role,
        "role_label": ROLE_LABELS.get(role, role),
        "can_manage_users": role == "admin",
        "can_plan": role == "admin",
        "edit_pages": [],
    }
    if role == "admin":
        perms["edit_pages"] = [
            "Majors", "Courses", "Professors", "Faculties", "Buildings",
            "Rooms", "RoomTypes", "Planning", "Schedule", "Users",
        ]
    elif role == "group_manager":
        perms["edit_pages"] = ["Majors", "Courses", "Professors"]
    elif role == "facility_manager":
        perms["edit_pages"] = ["Buildings", "Rooms", "RoomTypes"]
    return perms


def build_permission_guard(api, db):
    def deny(message: str) -> dict:
        return {"ok": False, "error": message, "forbidden": True}

    def professor_majors(code: str) -> list[str]:
        try:
            return db.list_professor_majors(code)
        except Exception:
            return []

    def guard(name: str, payload: dict) -> dict | None:
        user = getattr(api, "current_user", None)
        if name in ("auth.login", "auth.logout"):
            return None
        if not user:
            return {"ok": False, "error": "برای انجام این عملیات باید وارد شوید",
                    "auth_required": True}
        role = user.get("role")
        if name in ("auth.me",):
            return None
        if name.startswith("users."):
            return None if role == "admin" else deny("دسترسی به مدیریت کاربران مجاز نیست")
        if name in _ADMIN_COMMANDS:
            return None if role == "admin" else deny("این عملیات فقط برای مدیر کل مجاز است")
        if role == "admin":
            return None
        write_names = {
            "majors.create", "majors.update", "majors.delete", "majors.import_excel",
        }
        is_write = (
            name in _ADMIN_COMMANDS
            or name in _GROUP_MANAGER_COMMANDS
            or name in _FACILITY_COMMANDS
            or name in write_names
            or name.endswith((".create", ".update", ".delete", ".import_excel",
                              ".upsert", ".replace", ".set", ".add"))
        )
        if not is_write:
            return None
        if role == "reporter":
            return deny("دسترسی گزارش گیرنده فقط مشاهده و خروجی است")
        if role == "facility_manager":
            if name in _FACILITY_COMMANDS:
                return None
            return deny("این عملیات برای مسئول برگزاری مجاز نیست")
        if role == "group_manager":
            own = set(user.get("major_codes") or [])
            if name in ("courses.update", "courses.delete"):
                major_code = str(payload.get("major_code") or "").strip()
                if not major_code:
                    try:
                        existing = db.get_course(
                            str(payload.get("code") or "").strip(), None
                        )
                    except Exception:
                        existing = None
                    major_code = str((existing or {}).get("major_code") or "")
                if not major_code or major_code not in own:
                    return deny("فقط دروس رشته‌های تخصیص‌یافته شما قابل تغییر است")
                if name == "courses.update":
                    target = str(
                        (payload.get("data") or {}).get("major_code") or ""
                    ).strip()
                    if target and target not in own:
                        return deny("فقط رشته‌های تخصیص‌یافته شما قابل انتخاب است")
                return None
            if name not in _GROUP_MANAGER_COMMANDS:
                return deny("این عملیات برای مدیر گروه مجاز نیست")
            if name == "majors.update":
                code = str(payload.get("code") or "").strip()
                if code not in own:
                    return deny("فقط رشته‌های تخصیص‌یافته قابل ویرایش است")
                return None
            if name.startswith("professors."):
                if name == "professors.create":
                    target = set((payload.get("data") or {}).get("major_codes") or [])
                    if not target or not (target & own):
                        return deny("حداقل یکی از رشته‌های استاد باید با رشته‌های شما مشترک باشد")
                    if not target.issubset(own):
                        return deny("فقط رشته‌های تخصیص‌یافته شما قابل انتخاب است")
                    return None
                code = str(payload.get("code") or "").strip()
                if not (set(professor_majors(code)) & own):
                    return deny("استاد در رشته‌های شما نیست")
                if name == "professors.update":
                    data = payload.get("data") or {}
                    if isinstance(data.get("major_codes"), list):
                        target = set(data.get("major_codes") or [])
                        if not target.issubset(own):
                            return deny("فقط رشته‌های تخصیص‌یافته شما قابل انتخاب است")
                return None
            if name == "professor_majors.set":
                code = str(payload.get("professor_code") or "").strip()
                if not (set(professor_majors(code)) & own):
                    return deny("استاد در رشته‌های شما نیست")
                target = set(payload.get("major_codes") or [])
                if not target.issubset(own):
                    return deny("فقط رشته‌های تخصیص‌یافته شما قابل انتخاب است")
                return None
            if name.startswith("professor_"):
                code = str(payload.get("professor_code") or "").strip()
                if not (set(professor_majors(code)) & own):
                    return deny("استاد در رشته‌های شما نیست")
                return None
            return deny("این عملیات برای مدیر گروه مجاز نیست")
        return deny("دسترسی مجاز نیست")

    return guard


def register_commands(api, db) -> None:
    _register_auth_commands(api, db)
    _register_users_commands(api, db)
    _register_professor_majors_commands(api, db)
    _register_majors_commands(api, db)
    _register_room_types_commands(api, db)
    _register_courses_commands(api, db)
    _register_professors_commands(api, db)
    _register_professor_courses_commands(api, db)
    _register_professor_free_times_commands(api, db)
    _register_faculties_commands(api, db)
    _register_buildings_commands(api, db)
    _register_rooms_commands(api, db)
    _register_room_free_times_commands(api, db)
    _register_course_setups_commands(api, db)

    def schedule_preview(payload: dict) -> dict:
        majors = payload.get("majors") or []
        terms = payload.get("terms") or []
        overrides = payload.get("overrides") or {}
        course_setups = payload.get("course_setups") or {}
        optional_courses = payload.get("optional_courses") or []
        if not majors or not terms:
            return {"ok": False, "error": "رشته و ترم را انتخاب کنید"}
        try:
            context = db.load_scheduling_context()
            engine = SchedulerEngine(
                context, majors, terms, overrides,
                course_setups=course_setups,
                optional_courses=optional_courses,
            )
            return {
                "ok": True,
                "offerings": [o.to_dict() for o in engine.offerings.values()],
            }
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def schedule_courses(payload: dict) -> dict:
        majors = payload.get("majors") or []
        terms = payload.get("terms") or []
        if not majors or not terms:
            return {"ok": True, "items": []}
        try:
            items = db.get_courses_for_major_terms(majors, terms)
            return {"ok": True, "items": items}
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def schedule_start(payload: dict) -> dict:
        global _engine, _engine_thread
        with _engine_lock:
            if _engine_thread is not None and _engine_thread.is_alive():
                return {"ok": False, "error": "یک چیدمان در حال اجراست"}
            majors = payload.get("majors") or []
            terms = payload.get("terms") or []
            overrides = payload.get("overrides") or {}
            course_setups = payload.get("course_setups") or {}
            optional_courses = payload.get("optional_courses") or []
            if not majors or not terms:
                return {"ok": False, "error": "رشته و ترم را انتخاب کنید"}
            try:
                context = db.load_scheduling_context()
                _engine = SchedulerEngine(
                    context, majors, terms, overrides,
                    course_setups=course_setups,
                    optional_courses=optional_courses,
                )
            except Exception as exc:
                return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
            _engine_thread = threading.Thread(
                target=_run_engine_thread, daemon=True, name="scheduler-engine"
            )
            _engine_thread.start()
        return {"ok": True, "started": True}

    def schedule_progress(payload: dict) -> dict:
        engine = _engine
        if engine is None:
            return {"ok": True, "state": ProgressState().to_dict()}
        return {"ok": True, "state": engine.progress.to_dict()}

    def schedule_cancel(payload: dict) -> dict:
        engine = _engine
        if engine is not None:
            engine.cancel()
        return {"ok": True}

    def schedule_result(payload: dict) -> dict:
        engine = _engine
        if engine is None or engine.last_result is None:
            return {"ok": False, "error": "نتیجه‌ای موجود نیست"}
        return {"ok": True, "result": engine.last_result.to_dict()}

    def _resolve_result_dict(payload: dict) -> dict | None:
        res = payload.get("result") or payload.get("payload")
        if isinstance(res, dict):
            return res
        engine = _engine
        if engine is None or engine.last_result is None:
            return None
        return engine.last_result.to_dict()

    def schedule_save_snapshot(payload: dict) -> dict:
        result_dict = _resolve_result_dict(payload)
        if result_dict is None:
            return {"ok": False, "error": "نتیجه‌ای موجود نیست"}
        name = str(payload.get("name") or "snapshot")
        try:
            saved = db.save_snapshot(name, result_dict)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": True, **saved}

    def schedule_list_snapshots(payload: dict) -> dict:
        try:
            return {"ok": True, "items": db.list_snapshots()}
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def schedule_load_snapshot(payload: dict) -> dict:
        try:
            sid = int(payload.get("id") or 0)
        except (TypeError, ValueError):
            return {"ok": False, "error": "شناسه معتبر نیست"}
        try:
            snapshot = db.get_snapshot(sid)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        if snapshot is None:
            return {"ok": False, "error": "اسنپ‌شات پیدا نشد"}
        return {"ok": True, "snapshot": snapshot}

    def schedule_delete_snapshot(payload: dict) -> dict:
        try:
            sid = int(payload.get("id") or 0)
        except (TypeError, ValueError):
            return {"ok": False, "error": "شناسه معتبر نیست"}
        try:
            ok = db.delete_snapshot(sid)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
        return {"ok": bool(ok)}

    def schedule_export(payload: dict) -> dict:
        result_dict = _resolve_result_dict(payload)
        if result_dict is None:
            return {"ok": False, "error": "نتیجه‌ای موجود نیست"}
        filename = str(payload.get("filename") or "schedule.json")
        try:
            export_fn = getattr(api, "export_json", None)
            if export_fn is None:
                return {"ok": False, "error": "export_json در دسترس نیست"}
            return export_fn(result_dict, filename)
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def schedule_current_engine(payload: dict) -> dict:
        engine = _engine
        if engine is None:
            return {"ok": False, "error": "چیدمانی در جریان نیست"}
        return {
            "ok": True,
            "progress": engine.progress.to_dict(),
            "running": _engine_thread is not None and _engine_thread.is_alive(),
        }

    api.register_command("schedule.preview", schedule_preview)
    api.register_command("schedule.courses", schedule_courses)
    api.register_command("schedule.start", schedule_start)
    api.register_command("schedule.progress", schedule_progress)
    api.register_command("schedule.cancel", schedule_cancel)
    api.register_command("schedule.result", schedule_result)
    api.register_command("schedule.save_snapshot", schedule_save_snapshot)
    api.register_command("schedule.list_snapshots", schedule_list_snapshots)
    api.register_command("schedule.load_snapshot", schedule_load_snapshot)
    api.register_command("schedule.delete_snapshot", schedule_delete_snapshot)
    api.register_command("schedule.export", schedule_export)
    api.register_command("schedule.status", schedule_current_engine)

    try:
        api.permission_guard = build_permission_guard(api, db)
    except Exception:
        _logger.error("permission guard setup failed", exc_info=True)

    hook = getattr(api, "add_shutdown_hook", None)
    if callable(hook):
        hook(shutdown_engine)