from __future__ import annotations

import logging
from typing import Iterable

from ScheduleEngin.Models import (
    DAYS_FA,
    DAYS_PER_WEEK,
    GRID_MINUTES,
    DAY_START_MIN,
    DAY_END_MIN,
    STATUS_COMPLETE_FULL,
    STATUS_COMPLETE_MISSING_RESOURCES,
    STATUS_COMPLETE_WITH_SOFT,
    STATUS_INCOMPLETE,
    STATUS_INVALID,
    Offering,
    RelaxLevel,
    TimeSlot,
    Violation,
)

_logger = logging.getLogger(__name__)

STATUS_LABELS = {
    STATUS_COMPLETE_FULL: "کامل و به‌طور کامل تخصیص‌یافته",
    STATUS_COMPLETE_MISSING_RESOURCES: "کامل، با نیاز به تخصیص دستی استاد یا اتاق",
    STATUS_COMPLETE_WITH_SOFT: "کامل، با نقض برخی ترجیحات نرم",
    STATUS_INCOMPLETE: "ناقص — برخی دروس زمان‌بندی نشده‌اند",
    STATUS_INVALID: "نامعتبر — نقض محدودیت سخت",
}

HARD_CODES = frozenset({
    "UNASSIGNED_OFFERING",
    "INVALID_DURATION",
    "INVALID_TIME_SLOT",
    "DURATION_MISMATCH",
    "GROUP_TIME_CONFLICT",
})


def slots_overlap(a: TimeSlot, b: TimeSlot) -> bool:
    if a.day != b.day:
        return False
    return a.start_min < b.end_min and b.start_min < a.end_min


def slot_fits_in_free(slot: TimeSlot, free_by_day: dict[int, list[tuple[int, int]]]) -> bool:
    for s, e in free_by_day.get(slot.day, ()):
        if s <= slot.start_min and slot.end_min <= e:
            return True
    return False


def has_free_time_defined(free_by_day: dict[int, list[tuple[int, int]]] | None) -> bool:
    if not free_by_day:
        return False
    return any(bool(day_intervals) for day_intervals in free_by_day.values())


def intervals_gap_sum(slots: list[TimeSlot]) -> int:
    by_day: dict[int, list[TimeSlot]] = {}
    for s in slots:
        by_day.setdefault(s.day, []).append(s)
    total = 0
    for day_slots in by_day.values():
        day_slots.sort(key=lambda s: s.start_min)
        for prev, nxt in zip(day_slots, day_slots[1:]):
            gap = nxt.start_min - prev.end_min
            if gap > 0:
                total += gap
    return total


def offering_all_groups(off: Offering) -> list[tuple[str, int]]:
    primary = (off.major_code, off.term)
    extras = [(str(g[0]), int(g[1])) for g in off.extra_groups if len(g) >= 2]
    return [primary] + extras


def find_room_conflicts(offerings: Iterable[Offering]) -> list[tuple[Offering, Offering]]:
    by_room: dict[str, list[Offering]] = {}
    for off in offerings:
        if off.room_code and off.slot:
            by_room.setdefault(off.room_code, []).append(off)

    conflicts: list[tuple[Offering, Offering]] = []
    for lst in by_room.values():
        lst.sort(key=lambda o: (o.slot.day, o.slot.start_min))
        for i, a in enumerate(lst):
            for b in lst[i + 1:]:
                if slots_overlap(a.slot, b.slot):
                    conflicts.append((a, b))
                elif b.slot.day > a.slot.day or b.slot.start_min >= a.slot.end_min:
                    break
    return conflicts


def find_professor_conflicts(offerings: Iterable[Offering]) -> list[tuple[Offering, Offering]]:
    by_prof: dict[str, list[Offering]] = {}
    for off in offerings:
        if off.professor_code and off.slot:
            by_prof.setdefault(off.professor_code, []).append(off)

    conflicts: list[tuple[Offering, Offering]] = []
    for lst in by_prof.values():
        lst.sort(key=lambda o: (o.slot.day, o.slot.start_min))
        for i, a in enumerate(lst):
            for b in lst[i + 1:]:
                if slots_overlap(a.slot, b.slot):
                    conflicts.append((a, b))
                elif b.slot.day > a.slot.day or b.slot.start_min >= a.slot.end_min:
                    break
    return conflicts


def group_by_major_term(offerings: Iterable[Offering]) -> dict[tuple[str, int], list[Offering]]:
    groups: dict[tuple[str, int], list[Offering]] = {}
    for off in offerings:
        for g in offering_all_groups(off):
            groups.setdefault(g, []).append(off)
    return groups


def cluster_map(offerings: Iterable[Offering]) -> dict[tuple[str, int], int]:
    parent: dict[tuple[str, int], tuple[str, int]] = {}

    def find(node: tuple[str, int]) -> tuple[str, int]:
        parent.setdefault(node, node)
        root = node
        while parent[root] != root:
            root = parent[root]
        while parent[node] != root:
            parent[node], node = root, parent[node]
        return root

    def union(a: tuple[str, int], b: tuple[str, int]) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    for off in offerings:
        groups = [g for g in offering_all_groups(off)]
        for group in groups:
            find(group)
        for other in groups[1:]:
            union(groups[0], other)

    roots: dict[tuple[str, int], int] = {}
    result: dict[tuple[str, int], int] = {}
    for node in list(parent.keys()):
        root = find(node)
        if root not in roots:
            roots[root] = len(roots)
        result[node] = roots[root]
    return result


def check_group_conflicts(offerings: list[Offering]) -> list[Violation]:
    violations: list[Violation] = []
    scheduled = [o for o in offerings if o.slot is not None]
    groups = group_by_major_term(scheduled)
    seen: set[tuple[str, str, str, int]] = set()

    for (major, term), group in sorted(groups.items(), key=lambda kv: (str(kv[0][0]), int(kv[0][1]))):
        ordered = sorted(group, key=lambda o: (o.slot.day, o.slot.start_min))
        for i, a in enumerate(ordered):
            for b in ordered[i + 1:]:
                if b.slot.day > a.slot.day or (
                    b.slot.day == a.slot.day and b.slot.start_min >= a.slot.end_min
                ):
                    break
                if a.code == b.code:
                    continue
                if not slots_overlap(a.slot, b.slot):
                    continue
                key = (str(a.code), str(b.code), str(major), int(term))
                if key in seen:
                    continue
                seen.add(key)
                violations.append(Violation(
                    level=RelaxLevel.HARD,
                    code="GROUP_TIME_CONFLICT",
                    offering_code=a.code,
                    message=(
                        f"تداخل زمانی بین «{a.course_name}» و «{b.course_name}» "
                        f"در رشته {major}، ترم {term}"
                    ),
                    context={
                        "major": major,
                        "term": int(term),
                        "offering_a": a.code,
                        "offering_b": b.code,
                        "course_a": a.course_code,
                        "course_b": b.course_code,
                        "slot_a": a.slot.to_dict(),
                        "slot_b": b.slot.to_dict(),
                    },
                ))
    return violations


def check_manual_conflicts(offerings: list[Offering]) -> list[Violation]:
    by_course: dict[str, list[Offering]] = {}
    for o in offerings:
        if o.slot is not None:
            by_course.setdefault(o.course_code, []).append(o)

    pair_levels: dict[tuple[str, str], int] = {}
    pair_refs: dict[tuple[str, str], tuple[Offering, Offering]] = {}

    for o in offerings:
        if o.slot is None:
            continue
        for conf in o.manual_conflicts:
            if not conf.with_course_code:
                continue
            for other in by_course.get(conf.with_course_code, []):
                if other.code == o.code:
                    continue
                if not slots_overlap(o.slot, other.slot):
                    continue
                key = tuple(sorted([o.code, other.code]))
                prev = pair_levels.get(key, 0)
                if conf.level > prev:
                    pair_levels[key] = conf.level
                    pair_refs[key] = (o, other)

    violations: list[Violation] = []
    for key, lvl in pair_levels.items():
        a, b = pair_refs[key]
        if lvl <= 1:
            level = RelaxLevel.MANUAL_L1
        elif lvl == 2:
            level = RelaxLevel.MANUAL_L2
        else:
            level = RelaxLevel.MANUAL_L3
        violations.append(Violation(
            level=level,
            code=f"MANUAL_L{lvl}",
            offering_code=a.code,
            message=(
                f"تداخل دستی سطح {lvl} بین «{a.course_name}» و «{b.course_name}»"
            ),
            context={
                "offering_a": a.code,
                "offering_b": b.code,
                "course_a": a.course_code,
                "course_b": b.course_code,
                "level": lvl,
                "slot_a": a.slot.to_dict() if a.slot else None,
                "slot_b": b.slot.to_dict() if b.slot else None,
            },
        ))
    violations.sort(key=lambda v: (int(v.level), v.message), reverse=True)
    return violations


def compute_soft_violations(
    offerings: list[Offering],
    room_faculty: dict[str, str] | None = None,
    compactness_days_threshold: int = 5,
    gap_minutes_threshold: int = 60,
    faculty_hop_threshold: int = 1,
) -> list[Violation]:
    violations: list[Violation] = []
    groups = group_by_major_term(offerings)

    for (major, term), offs in groups.items():
        assigned = [o for o in offs if o.slot]
        if not assigned:
            continue

        if room_faculty:
            by_day: dict[int, set[str]] = {}
            for o in assigned:
                if o.room_code and o.room_code in room_faculty:
                    by_day.setdefault(o.slot.day, set()).add(room_faculty[o.room_code])
            total_hops = sum(max(0, len(facs) - 1) for facs in by_day.values())
            if total_hops >= faculty_hop_threshold and total_hops > 0:
                violations.append(Violation(
                    level=RelaxLevel.FACULTY_HOP,
                    code="FACULTY_HOP",
                    message=(
                        f"({major}, ترم {term}): {total_hops} جابه‌جایی بین دانشکده در طول هفته"
                    ),
                    context={
                        "major": major, "term": term,
                        "total_hops": total_hops,
                        "per_day": {
                            DAYS_FA[d]: sorted(facs) for d, facs in by_day.items()
                            if len(facs) > 1 and 0 <= d < DAYS_PER_WEEK
                        },
                    },
                ))

        days_used = sorted({o.slot.day for o in assigned})
        if len(days_used) >= compactness_days_threshold:
            violations.append(Violation(
                level=RelaxLevel.COMPACTNESS,
                code="COMPACTNESS",
                message=(
                    f"({major}, ترم {term}): در {len(days_used)} روز پخش شده است"
                ),
                context={
                    "major": major, "term": term,
                    "days_used": [
                        DAYS_FA[d] for d in days_used if 0 <= d < DAYS_PER_WEEK
                    ],
                    "days_count": len(days_used),
                },
            ))

        total_gap = intervals_gap_sum([o.slot for o in assigned])
        if total_gap >= gap_minutes_threshold:
            violations.append(Violation(
                level=RelaxLevel.GAPS,
                code="GAPS",
                message=(
                    f"({major}, ترم {term}): {total_gap} دقیقه فاصله بین کلاس‌ها"
                ),
                context={
                    "major": major, "term": term,
                    "total_gap_minutes": total_gap,
                },
            ))

    for o in offerings:
        if not o.has_effective_room:
            if o.lock_room and not o.room_code:
                violations.append(Violation(
                    level=RelaxLevel.ROOM_SHORTAGE,
                    code="LOCKED_ROOM_MISSING",
                    offering_code=o.code,
                    message=(
                        f"«{o.course_name}» روی اتاق قفل شده ولی اتاقی برای آن تعیین نشده است"
                    ),
                    context={
                        "course_code": o.course_code,
                        "locked": True,
                        "slot": o.slot.to_dict() if o.slot else None,
                    },
                ))
            else:
                violations.append(Violation(
                    level=RelaxLevel.ROOM_SHORTAGE,
                    code="PLACEHOLDER_ROOM",
                    offering_code=o.code,
                    message=(
                        f"«{o.course_name}» اتاق مشخصی ندارد — "
                        f"باید توسط مدیر تعیین شود"
                    ),
                    context={
                        "course_code": o.course_code,
                        "required_type": o.room_type_code,
                        "slot": o.slot.to_dict() if o.slot else None,
                    },
                ))

        if not o.has_effective_professor:
            if o.lock_professor and not o.professor_code:
                violations.append(Violation(
                    level=RelaxLevel.PROFESSOR_TIME,
                    code="LOCKED_PROFESSOR_MISSING",
                    offering_code=o.code,
                    message=(
                        f"«{o.course_name}» روی استاد قفل شده ولی استادی برای آن تعیین نشده است"
                    ),
                    context={
                        "course_code": o.course_code,
                        "locked": True,
                        "slot": o.slot.to_dict() if o.slot else None,
                    },
                ))
            else:
                violations.append(Violation(
                    level=RelaxLevel.PROFESSOR_TIME,
                    code="PLACEHOLDER_PROFESSOR",
                    offering_code=o.code,
                    message=(
                        f"«{o.course_name}» استاد مشخصی ندارد — "
                        f"باید توسط مدیر گروه تعیین شود"
                    ),
                    context={
                        "course_code": o.course_code,
                        "slot": o.slot.to_dict() if o.slot else None,
                    },
                ))

    violations.extend(check_manual_conflicts(offerings))

    return violations


def validate_full_schedule(
    offerings: list[Offering],
    professor_free: dict[str, dict[int, list[tuple[int, int]]]] | None = None,
    room_free: dict[str, dict[int, list[tuple[int, int]]]] | None = None,
    room_faculty: dict[str, str] | None = None,
    room_type: dict[str, str | None] | None = None,
    compactness_days_threshold: int = 5,
    gap_minutes_threshold: int = 60,
) -> tuple[bool, list[Violation]]:

    violations: list[Violation] = []

    for o in offerings:
        if o.slot is None:
            violations.append(Violation(
                level=RelaxLevel.HARD,
                code="UNASSIGNED_OFFERING",
                offering_code=o.code,
                message=f"«{o.course_name}» هیچ زمانی برای برگزاری ندارد",
                context={"course_code": o.course_code},
            ))
            continue

        slot = o.slot

        if not o.has_valid_duration:
            violations.append(Violation(
                level=RelaxLevel.HARD,
                code="INVALID_DURATION",
                offering_code=o.code,
                message=f"مدت جلسه‌ی «{o.course_name}» معتبر نیست",
                context={"session_minutes": o.session_minutes},
            ))

        if (
            slot.day < 0
            or slot.day >= DAYS_PER_WEEK
            or slot.start_min < DAY_START_MIN
            or slot.end_min > DAY_END_MIN
            or slot.start_min >= slot.end_min
            or slot.start_min % GRID_MINUTES != 0
            or slot.end_min % GRID_MINUTES != 0
        ):
            violations.append(Violation(
                level=RelaxLevel.HARD,
                code="INVALID_TIME_SLOT",
                offering_code=o.code,
                message=f"زمان انتخاب‌شده برای «{o.course_name}» خارج از محدوده مجاز است",
                context={"slot": slot.to_dict()},
            ))

        if slot.duration != o.effective_minutes:
            violations.append(Violation(
                level=RelaxLevel.HARD,
                code="DURATION_MISMATCH",
                offering_code=o.code,
                message=(
                    f"«{o.course_name}» {slot.duration} دقیقه چیده شده "
                    f"ولی باید {o.effective_minutes} دقیقه باشد"
                ),
                context={
                    "expected": o.effective_minutes,
                    "actual": slot.duration,
                },
            ))

    violations.extend(check_group_conflicts(offerings))

    for a, b in find_professor_conflicts(offerings):
        violations.append(Violation(
            level=RelaxLevel.PROFESSOR_TIME,
            code="PROF_CONFLICT",
            offering_code=a.code,
            message=(
                f"استاد {a.professor_code} بین "
                f"«{a.course_name}» و «{b.course_name}» تداخل دارد"
            ),
            context={
                "professor": a.professor_code,
                "other": b.code,
                "slot": a.slot.to_dict(),
                "other_slot": b.slot.to_dict(),
                "locked": bool(a.lock_professor or b.lock_professor),
            },
        ))

    for a, b in find_room_conflicts(offerings):
        violations.append(Violation(
            level=RelaxLevel.ROOM_SHORTAGE,
            code="ROOM_CONFLICT",
            offering_code=a.code,
            message=(
                f"اتاق {a.room_code} بین "
                f"«{a.course_name}» و «{b.course_name}» تداخل دارد"
            ),
            context={
                "room": a.room_code,
                "other": b.code,
                "slot": a.slot.to_dict(),
                "other_slot": b.slot.to_dict(),
                "locked": bool(a.lock_room or b.lock_room),
            },
        ))

    available_professors = {
        str(o.professor_code)
        for o in offerings
        if o.slot is not None and o.professor_code
    }
    available_rooms = {
        str(o.room_code)
        for o in offerings
        if o.slot is not None and o.room_code
    }

    for o in offerings:
        if o.slot is None:
            continue

        if o.has_effective_professor and professor_free is not None:
            free = professor_free.get(o.professor_code)
            if free is not None and has_free_time_defined(free):
                if not slot_fits_in_free(o.slot, free):
                    if o.lock_professor:
                        violations.append(Violation(
                            level=RelaxLevel.PROFESSOR_TIME,
                            code="LOCKED_PROFESSOR_UNAVAILABLE",
                            offering_code=o.code,
                            message=(
                                f"استاد قفل‌شده {o.professor_code} در زمان «{o.course_name}» "
                                f"آزاد نیست — قفل حفظ شده و نیاز به بررسی مدیر دارد"
                            ),
                            context={
                                "professor": o.professor_code,
                                "locked": True,
                                "slot": o.slot.to_dict(),
                            },
                        ))
                    else:
                        violations.append(Violation(
                            level=RelaxLevel.PROFESSOR_TIME,
                            code="PROFESSOR_UNAVAILABLE",
                            offering_code=o.code,
                            message=(
                                f"استاد {o.professor_code} در زمان کلاس "
                                f"«{o.course_name}» آزاد نیست"
                            ),
                            context={
                                "professor": o.professor_code,
                                "locked": False,
                                "slot": o.slot.to_dict(),
                            },
                        ))

        if o.has_effective_room:
            if room_type and o.room_type_code:
                actual = room_type.get(o.room_code)

                if actual != o.room_type_code:
                    violations.append(Violation(
                        level=RelaxLevel.ROOM_SHORTAGE,
                        code="ROOM_TYPE_MISMATCH",
                        offering_code=o.code,
                        message=(
                            f"اتاق {o.room_code} نوع «{actual or 'نامشخص'}» دارد "
                            f"ولی درس به نوع «{o.room_type_code}» نیاز دارد"
                        ),
                        context={
                            "room": o.room_code,
                            "required": o.room_type_code,
                            "actual": actual,
                            "locked": bool(o.lock_room),
                        },
                    ))

            if room_free is not None:
                free = room_free.get(o.room_code)
                if free is not None and has_free_time_defined(free):
                    if not slot_fits_in_free(o.slot, free):
                        if o.lock_room:
                            violations.append(Violation(
                                level=RelaxLevel.ROOM_SHORTAGE,
                                code="LOCKED_ROOM_UNAVAILABLE",
                                offering_code=o.code,
                                message=(
                                    f"اتاق قفل‌شده {o.room_code} در زمان «{o.course_name}» "
                                    f"آزاد نیست — قفل حفظ شده و نیاز به بررسی مدیر دارد"
                                ),
                                context={
                                    "room": o.room_code,
                                    "locked": True,
                                    "slot": o.slot.to_dict(),
                                },
                            ))
                        else:
                            violations.append(Violation(
                                level=RelaxLevel.ROOM_SHORTAGE,
                                code="ROOM_UNAVAILABLE",
                                offering_code=o.code,
                                message=(
                                    f"اتاق {o.room_code} در زمان کلاس "
                                    f"«{o.course_name}» آزاد نیست"
                                ),
                                context={
                                    "room": o.room_code,
                                    "locked": False,
                                    "slot": o.slot.to_dict(),
                                },
                            ))

    violations.extend(compute_soft_violations(
        offerings,
        room_faculty=room_faculty,
        compactness_days_threshold=compactness_days_threshold,
        gap_minutes_threshold=gap_minutes_threshold,
    ))

    fatal = any(int(v.level) >= int(RelaxLevel.HARD) for v in violations)

    return not fatal, violations


def classify_schedule(offerings: list[Offering], violations: list[Violation]) -> dict:
    hard = [v for v in violations if v.is_hard]
    soft = [v for v in violations if not v.is_hard]
    unassigned = [o for o in offerings if not o.is_assigned]
    missing_professors = [o for o in offerings if o.is_assigned and o.requires_professor]
    missing_rooms = [o for o in offerings if o.is_assigned and o.requires_room]
    locked_issues = [
        v for v in violations
        if v.code.startswith("LOCKED_") or bool(v.context.get("locked"))
    ]
    manual = [v for v in violations if v.code.startswith("MANUAL_L")]

    if unassigned:
        status = STATUS_INCOMPLETE
    elif hard:
        status = STATUS_INVALID
    elif missing_professors or missing_rooms:
        status = STATUS_COMPLETE_MISSING_RESOURCES
    elif soft:
        status = STATUS_COMPLETE_WITH_SOFT
    else:
        status = STATUS_COMPLETE_FULL

    return {
        "status": status,
        "status_label": STATUS_LABELS[status],
        "complete": not unassigned,
        "valid": not hard,
        "hard_violations": len(hard),
        "soft_violations": len(soft),
        "unassigned_count": len(unassigned),
        "missing_professors": len(missing_professors),
        "missing_rooms": len(missing_rooms),
        "manual_conflict_violations": len(manual),
        "locked_problems": len(locked_issues),
        "missing_both": len([
            o for o in offerings
            if o.is_assigned and o.requires_professor and o.requires_room
        ]),
    }


def build_lookup_maps(context: dict) -> dict:
    building_to_faculty = {b["code"]: b["faculty_code"] for b in context["buildings"]}
    return {
        "room_faculty": {
            r["code"]: building_to_faculty.get(r["building_code"], "")
            for r in context["rooms"]
        },
        "room_type": {
            r["code"]: r.get("room_type_code")
            for r in context["rooms"]
        },
        "professor_free": {
            p["code"]: p.get("free_intervals", {})
            for p in context["professors"]
        },
        "room_free": {
            r["code"]: r.get("free_intervals", {})
            for r in context["rooms"]
        },
    }


def summarize_violations(violations: list[Violation]) -> dict[int, int]:
    counts: dict[int, int] = {}
    for v in violations:
        counts[int(v.level)] = counts.get(int(v.level), 0) + 1
    return counts
