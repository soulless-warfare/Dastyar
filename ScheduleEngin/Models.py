from __future__ import annotations

from dataclasses import dataclass, field
from enum import IntEnum

DAYS_FA = ("شنبه", "یکشنبه", "دوشنبه", "سه‌شنبه", "چهارشنبه", "پنجشنبه")

DAYS_PER_WEEK = 6
GRID_MINUTES = 30
DAY_START_MIN = 420
DAY_END_MIN = 1320
VALID_MANUAL_LEVELS = (1, 2, 3)

STATUS_COMPLETE_FULL = "complete_full"
STATUS_COMPLETE_MISSING_RESOURCES = "complete_missing_resources"
STATUS_COMPLETE_WITH_SOFT = "complete_with_soft_violations"
STATUS_INCOMPLETE = "incomplete"
STATUS_INVALID = "invalid"


def min_to_time(m: int) -> str:
    h, mm = divmod(int(m), 60)
    return f"{h:02d}:{mm:02d}"


def round_up_to_grid(minutes: int, grid: int = GRID_MINUTES) -> int:
    if minutes <= 0:
        return 0
    return ((minutes + grid - 1) // grid) * grid


def validate_iso_time_range(start_min: int, end_min: int) -> bool:
    if start_min >= end_min:
        return False
    if start_min < DAY_START_MIN:
        return False
    if end_min > DAY_END_MIN:
        return False
    if start_min % GRID_MINUTES != 0:
        return False
    if end_min % GRID_MINUTES != 0:
        return False
    return True


class RelaxLevel(IntEnum):
    NONE = 0
    FACULTY_HOP = 1
    COMPACTNESS = 2
    GAPS = 3
    MANUAL_L1 = 4
    ROOM_SHORTAGE = 5
    MANUAL_L2 = 6
    PROFESSOR_TIME = 7
    MANUAL_L3 = 8
    HARD = 200

    @property
    def label(self) -> str:
        return {
            0: "بدون تخفیف",
            1: "جابه‌جایی بین دانشکده",
            2: "فشردگی دروس",
            3: "فضای خالی بین کلاس‌ها",
            4: "تداخل دستی سطح ۱",
            5: "کمبود اتاق",
            6: "تداخل دستی سطح ۲",
            7: "استاد بدون تخصیص",
            8: "تداخل دستی سطح ۳",
            200: "محدودیت سخت",
        }.get(int(self), "ناشناخته")


MANUAL_LEVEL_WEIGHT = {
    1: 4,
    2: 60,
    3: 600,
}


@dataclass
class TimeSlot:
    day: int
    start_min: int
    end_min: int

    @property
    def duration(self) -> int:
        return self.end_min - self.start_min

    @property
    def day_name(self) -> str:
        return DAYS_FA[self.day] if 0 <= self.day < DAYS_PER_WEEK else ""

    def clone(self) -> "TimeSlot":
        return TimeSlot(day=self.day, start_min=self.start_min, end_min=self.end_min)

    def to_dict(self) -> dict:
        return {
            "day": self.day,
            "day_name": self.day_name,
            "start_min": self.start_min,
            "end_min": self.end_min,
            "start": min_to_time(self.start_min),
            "end": min_to_time(self.end_min),
            "duration": self.duration,
        }

    @classmethod
    def from_dict(cls, d: dict) -> "TimeSlot":
        return cls(
            day=int(d["day"]),
            start_min=int(d["start_min"]),
            end_min=int(d["end_min"]),
        )


@dataclass
class ManualConflict:
    with_course_code: str
    level: int

    @property
    def relax_level(self) -> RelaxLevel:
        if self.level <= 1:
            return RelaxLevel.MANUAL_L1
        if self.level == 2:
            return RelaxLevel.MANUAL_L2
        return RelaxLevel.MANUAL_L3

    @property
    def weight(self) -> int:
        return MANUAL_LEVEL_WEIGHT.get(int(self.level), 0)

    def to_dict(self) -> dict:
        return {"with": self.with_course_code, "level": int(self.level)}

    @classmethod
    def from_dict(cls, d: dict) -> "ManualConflict":
        code = str(d.get("with", "")).strip()
        try:
            lvl = int(d.get("level", 1))
        except (TypeError, ValueError):
            lvl = 1
        if lvl not in VALID_MANUAL_LEVELS:
            lvl = min(VALID_MANUAL_LEVELS, key=lambda x: abs(x - lvl))
        return cls(with_course_code=code, level=lvl)


@dataclass
class Offering:
    code: str
    course_code: str

    course_name: str = ""
    major_code: str = ""
    term: int = 0
    session_minutes: int = 0
    room_type_code: str | None = None
    course_type: str = ""

    professor_code: str | None = None
    room_code: str | None = None
    slot: TimeSlot | None = None

    lock_professor: bool = False
    lock_room: bool = False
    lock_slot: bool = False

    placeholder_professor: bool = False
    placeholder_room: bool = False

    manual_conflicts: list[ManualConflict] = field(default_factory=list)

    extra_groups: list[tuple[str, int]] = field(default_factory=list)
    is_optional: bool = False
    offering_index: int = 1
    professors_secondary: list[str] = field(default_factory=list)
    source_setup_key: str = ""

    def __post_init__(self) -> None:
        if not self.professor_code:
            self.placeholder_professor = True
        if not self.room_code:
            self.placeholder_room = True

    @property
    def locked(self) -> bool:
        return self.lock_professor and self.lock_room and self.lock_slot

    @locked.setter
    def locked(self, value: bool) -> None:
        v = bool(value)
        self.lock_professor = v
        self.lock_room = v
        self.lock_slot = v

    @property
    def is_assigned(self) -> bool:
        return self.slot is not None

    @property
    def effective_minutes(self) -> int:
        if self.session_minutes <= 0:
            return 0
        return round_up_to_grid(self.session_minutes)

    @property
    def has_valid_duration(self) -> bool:
        return self.session_minutes > 0 and self.session_minutes % GRID_MINUTES == 0

    @property
    def group_key(self) -> tuple[str, int]:
        return (self.major_code, self.term)

    @property
    def all_groups(self) -> list[tuple[str, int]]:
        return [(self.major_code, self.term)] + list(self.extra_groups)

    @property
    def has_effective_professor(self) -> bool:
        return bool(self.professor_code) and not self.placeholder_professor

    @property
    def has_effective_room(self) -> bool:
        return bool(self.room_code) and not self.placeholder_room

    @property
    def requires_professor(self) -> bool:
        return not self.has_effective_professor

    @property
    def requires_room(self) -> bool:
        return not self.has_effective_room

    def clear_professor(self) -> None:
        self.professor_code = None
        self.placeholder_professor = True

    def assign_professor(self, professor_code: str | None) -> None:
        self.professor_code = str(professor_code) if professor_code else None
        self.placeholder_professor = not bool(self.professor_code)

    def clear_room(self) -> None:
        self.room_code = None
        self.placeholder_room = True

    def assign_room(self, room_code: str | None) -> None:
        self.room_code = str(room_code) if room_code else None
        self.placeholder_room = not bool(self.room_code)

    def clone(self) -> "Offering":
        return Offering(
            code=self.code,
            course_code=self.course_code,
            course_name=self.course_name,
            major_code=self.major_code,
            term=self.term,
            session_minutes=self.session_minutes,
            room_type_code=self.room_type_code,
            course_type=self.course_type,
            professor_code=self.professor_code,
            room_code=self.room_code,
            slot=self.slot.clone() if self.slot else None,
            lock_professor=self.lock_professor,
            lock_room=self.lock_room,
            lock_slot=self.lock_slot,
            placeholder_professor=self.placeholder_professor,
            placeholder_room=self.placeholder_room,
            manual_conflicts=[
                ManualConflict(c.with_course_code, c.level)
                for c in self.manual_conflicts
            ],
            extra_groups=[(g[0], int(g[1])) for g in self.extra_groups],
            is_optional=self.is_optional,
            offering_index=self.offering_index,
            professors_secondary=list(self.professors_secondary),
            source_setup_key=self.source_setup_key,
        )

    def set_manual_conflict(self, with_course_code: str, level: int) -> None:
        code = str(with_course_code).strip()
        try:
            lvl = int(level)
        except (TypeError, ValueError):
            lvl = 1
        if lvl not in VALID_MANUAL_LEVELS:
            lvl = min(VALID_MANUAL_LEVELS, key=lambda x: abs(x - lvl))
        for c in self.manual_conflicts:
            if c.with_course_code == code:
                c.level = lvl
                return
        self.manual_conflicts.append(ManualConflict(code, lvl))

    def remove_manual_conflict(self, with_course_code: str) -> bool:
        before = len(self.manual_conflicts)
        self.manual_conflicts = [
            c for c in self.manual_conflicts
            if c.with_course_code != with_course_code
        ]
        return len(self.manual_conflicts) < before

    def to_dict(self) -> dict:
        return {
            "code": self.code,
            "course_code": self.course_code,
            "course_name": self.course_name,
            "major_code": self.major_code,
            "term": self.term,
            "session_minutes": self.session_minutes,
            "effective_minutes": self.effective_minutes,
            "has_valid_duration": self.has_valid_duration,
            "room_type_code": self.room_type_code,
            "course_type": self.course_type,
            "professor_code": self.professor_code,
            "room_code": self.room_code,
            "slot": self.slot.to_dict() if self.slot else None,
            "lock_professor": self.lock_professor,
            "lock_room": self.lock_room,
            "lock_slot": self.lock_slot,
            "locked": self.locked,
            "placeholder_professor": self.placeholder_professor,
            "placeholder_room": self.placeholder_room,
            "has_effective_professor": self.has_effective_professor,
            "has_effective_room": self.has_effective_room,
            "requires_professor": self.requires_professor,
            "requires_room": self.requires_room,
            "is_assigned": self.is_assigned,
            "manual_conflicts": [c.to_dict() for c in self.manual_conflicts],
            "extra_groups": [[g[0], int(g[1])] for g in self.extra_groups],
            "is_optional": self.is_optional,
            "offering_index": self.offering_index,
            "professors_secondary": list(self.professors_secondary),
            "source_setup_key": self.source_setup_key,
            "all_groups": [[g[0], int(g[1])] for g in self.all_groups],
        }

    @classmethod
    def from_course(cls, course: dict, code: str) -> "Offering":
        return cls(
            code=code,
            course_code=course["code"],
            course_name=course.get("name", ""),
            major_code=course.get("major_code", ""),
            term=int(course.get("term", 1)),
            session_minutes=int(course.get("session_minutes", 0)),
            room_type_code=course.get("room_type_code") or None,
            course_type=course.get("course_type", ""),
            is_optional=bool(course.get("is_optional", False)),
        )

    @classmethod
    def from_dict(cls, d: dict) -> "Offering":
        slot_data = d.get("slot")
        slot = TimeSlot.from_dict(slot_data) if slot_data else None
        conflicts: list[ManualConflict] = []
        for c in d.get("manual_conflicts", []) or []:
            try:
                conflicts.append(ManualConflict.from_dict(c))
            except Exception:
                continue
        extra_groups: list[tuple[str, int]] = []
        for g in d.get("extra_groups", []) or []:
            try:
                if isinstance(g, (list, tuple)) and len(g) >= 2:
                    extra_groups.append((str(g[0]), int(g[1])))
            except (TypeError, ValueError):
                continue
        professors_secondary = [
            str(x) for x in (d.get("professors_secondary", []) or [])
        ]
        professor_code = d.get("professor_code")
        room_code = d.get("room_code")
        legacy_locked = bool(d.get("locked", False))
        lock_professor = bool(d.get("lock_professor", legacy_locked))
        lock_room = bool(d.get("lock_room", legacy_locked))
        lock_slot = bool(d.get("lock_slot", legacy_locked))
        return cls(
            code=str(d["code"]),
            course_code=str(d["course_code"]),
            course_name=str(d.get("course_name", "")),
            major_code=str(d.get("major_code", "")),
            term=int(d.get("term", 0)),
            session_minutes=int(d.get("session_minutes", 0)),
            room_type_code=d.get("room_type_code"),
            course_type=str(d.get("course_type", "")),
            professor_code=str(professor_code) if professor_code else None,
            room_code=str(room_code) if room_code else None,
            slot=slot,
            lock_professor=lock_professor,
            lock_room=lock_room,
            lock_slot=lock_slot,
            placeholder_professor=bool(
                d.get("placeholder_professor", not bool(professor_code))
            ),
            placeholder_room=bool(
                d.get("placeholder_room", not bool(room_code))
            ),
            manual_conflicts=conflicts,
            extra_groups=extra_groups,
            is_optional=bool(d.get("is_optional", False)),
            offering_index=int(d.get("offering_index", 1)),
            professors_secondary=professors_secondary,
            source_setup_key=str(d.get("source_setup_key", "")),
        )


@dataclass
class CourseSetup:
    course_code: str
    major_code: str
    term: int
    num_offerings: int = 1
    parallel_with: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "course_code": self.course_code,
            "major_code": self.major_code,
            "term": self.term,
            "num_offerings": self.num_offerings,
            "parallel_with": list(self.parallel_with),
        }

    @classmethod
    def from_dict(cls, d: dict) -> "CourseSetup":
        return cls(
            course_code=str(d["course_code"]),
            major_code=str(d.get("major_code", "")),
            term=int(d.get("term", 0)),
            num_offerings=int(d.get("num_offerings", 1)),
            parallel_with=[str(x) for x in (d.get("parallel_with", []) or [])],
        )


def generate_offering_codes(count: int, prefix: str = "OFF") -> list[str]:
    return [f"{prefix}-{i + 1:04d}" for i in range(count)]


@dataclass
class Violation:
    level: RelaxLevel
    offering_code: str | None = None
    message: str = ""
    code: str = ""
    context: dict = field(default_factory=dict)

    @property
    def is_hard(self) -> bool:
        return int(self.level) >= int(RelaxLevel.HARD)

    def to_dict(self) -> dict:
        return {
            "level": int(self.level),
            "level_label": self.level.label,
            "code": self.code,
            "offering_code": self.offering_code,
            "message": self.message,
            "is_hard": self.is_hard,
            "context": dict(self.context),
        }


@dataclass
class ScheduleResult:
    ok: bool = True
    error: str | None = None
    offerings: dict[str, Offering] = field(default_factory=dict)
    violations: list[Violation] = field(default_factory=list)
    stats: dict = field(default_factory=dict)
    elapsed_sec: float = 0.0

    def to_dict(self) -> dict:
        return {
            "ok": self.ok,
            "error": self.error,
            "offerings": {k: o.to_dict() for k, o in self.offerings.items()},
            "violations": [v.to_dict() for v in self.violations],
            "stats": dict(self.stats),
            "elapsed_sec": self.elapsed_sec,
        }


@dataclass
class ProgressState:
    phase: str = "idle"
    percent: float = 0.0
    message: str = ""
    done: bool = False
    result: ScheduleResult | None = None

    def to_dict(self) -> dict:
        return {
            "phase": self.phase,
            "percent": float(self.percent),
            "message": self.message,
            "done": self.done,
            "result": self.result.to_dict() if self.result else None,
        }
