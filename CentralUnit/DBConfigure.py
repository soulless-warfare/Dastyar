from __future__ import annotations

import hashlib
import hmac
import json
import logging
import re
import secrets
import sqlite3
import threading
from pathlib import Path
from typing import Any, Iterable

from ScheduleEngin.Models import DAYS_FA, min_to_time

try:
    from openpyxl import Workbook, load_workbook
    _OPENPYXL_AVAILABLE = True
except ImportError:
    Workbook = None
    load_workbook = None
    _OPENPYXL_AVAILABLE = False

_logger = logging.getLogger(__name__)

DAY_INDEX = {name: idx for idx, name in enumerate(DAYS_FA)}

MINUTE_GRID = 30

MAJORS_HEADERS = ["کد رشته", "نام رشته", "مقطع", "تعداد ترم", "کد دانشکده", "استان"]
MAJORS_FIELDS = ["code", "name", "degree", "term_count", "faculty_code", "province"]

COURSES_HEADERS = [
    "درس", "کداستاندارد", "نوع‌درس", "واحدتئوری", "واحدعملی",
    "ساعت‌تئوری", "ساعت‌عملی", "پیش‌نیازها", "کدپیش‌نیازها",
    "حداقل‌ترم‌گذرانده", "حداقل‌واحدپاس‌شده", "سبددرسی",
    "سبد‌غیرهم‌ترم", "ترم‌پیشنهادی",
]
COURSES_FIELDS = [
    "name", "code", "course_type", "theory_units", "practical_units",
    "theory_hours", "practical_hours", "prerequisites", "prerequisite_codes",
    "min_term_passed", "min_units_passed", "course_basket",
    "non_same_term_basket", "suggested_term",
]

PROFESSORS_HEADERS = ["کد استاد", "نام استاد", "کد ملی", "تلفن", "مدرک", "نوع همکاری"]
PROFESSORS_FIELDS = ["code", "name", "national_id", "phone", "degree", "collaboration_type"]

PROFESSOR_EXPORT_HEADERS = [
    "کد استاد", "نام استاد", "کد ملی", "تلفن", "مدرک", "نوع همکاری",
    "رشته‌های قابل تدریس", "دروس قابل تدریس", "زمان‌های آزاد",
]
PROFESSOR_EXPORT_FIELDS = PROFESSORS_FIELDS + [
    "major_codes_text", "course_codes_text", "free_times_text",
]

FACULTIES_HEADERS = ["کد دانشکده", "نام دانشکده", "مکان"]
FACULTIES_FIELDS = ["code", "name", "location"]

BUILDINGS_HEADERS = ["کد ساختمان", "کد دانشکده", "نام ساختمان"]
BUILDINGS_FIELDS = ["code", "faculty_code", "name"]

ROOMS_HEADERS = ["کد اتاق", "کد ساختمان", "نوع اتاق"]
ROOMS_FIELDS = ["code", "building_code", "room_type_code"]

ROOM_TYPES_HEADERS = ["کد نوع اتاق", "نام نوع اتاق", "امکانات"]
ROOM_TYPES_FIELDS = ["code", "name", "facilities"]

# سرستون‌های قدیمی (انگلیسی) که برای سازگاری با فایل‌های قبلی هم پذیرفته می‌شوند
LEGACY_COURSE_FIELDS = [
    "major_code", "session_minutes", "term", "room_type_code",
    "unit_type", "exam_date", "national_group", "is_optional",
]

_HEADER_TABLES = {
    "majors": (MAJORS_HEADERS, MAJORS_FIELDS),
    "courses": (COURSES_HEADERS, COURSES_FIELDS),
    "professors": (PROFESSORS_HEADERS, PROFESSORS_FIELDS),
    "faculties": (FACULTIES_HEADERS, FACULTIES_FIELDS),
    "buildings": (BUILDINGS_HEADERS, BUILDINGS_FIELDS),
    "rooms": (ROOMS_HEADERS, ROOMS_FIELDS),
    "room_types": (ROOM_TYPES_HEADERS, ROOM_TYPES_FIELDS),
}


def _norm_header(text: Any) -> str:
    s = str(text if text is not None else "").strip()
    for ch in ("\u200c", "\u200d", "\u200e", "\u200f", "\ufeff"):
        s = s.replace(ch, "")
    s = re.sub(r"\s+", "", s)
    s = s.replace("\u064a", "\u06cc").replace("\u0643", "\u06a9")
    return s


def _header_lookup(kind: str) -> dict[str, str]:
    headers, fields = _HEADER_TABLES[kind]
    lookup: dict[str, str] = {}
    for header, field in zip(headers, fields):
        lookup[_norm_header(header)] = field
    for field in fields:
        lookup.setdefault(_norm_header(field), field)
    if kind == "courses":
        for field in LEGACY_COURSE_FIELDS:
            lookup.setdefault(_norm_header(field), field)
        lookup.setdefault(_norm_header("کد درس"), "code")
        lookup.setdefault(_norm_header("نام درس"), "name")
    return lookup


def excel_supported() -> bool:
    return _OPENPYXL_AVAILABLE


def _require_openpyxl() -> None:
    if not _OPENPYXL_AVAILABLE:
        raise ImportError("openpyxl نصب نیست. لطفاً با pip install openpyxl نصب کنید")


class _ImportErr(ValueError):
    def __init__(self, column: str, message: str):
        super().__init__(message)
        self.column = column


def _req_str(rec: dict, col: str) -> str:
    v = rec.get(col)
    if v is None:
        raise _ImportErr(col, "مقدار الزامی است")
    if isinstance(v, float) and v.is_integer():
        s = str(int(v))
    else:
        s = str(v).strip()
    if not s:
        raise _ImportErr(col, "مقدار الزامی است")
    return s


def _opt_str(rec: dict, col: str, default: str = "") -> str:
    v = rec.get(col)
    if v is None:
        return default
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v).strip()


def _opt_int(rec: dict, col: str, default: int, min_val: int | None = None) -> int:
    v = rec.get(col)
    if v is None or (isinstance(v, str) and v.strip() == ""):
        return default
    if isinstance(v, bool):
        raise _ImportErr(col, "باید عدد باشد")
    if isinstance(v, int):
        n = v
    else:
        try:
            f = float(v)
            if not f.is_integer():
                raise _ImportErr(col, "باید عدد صحیح باشد")
            n = int(f)
        except _ImportErr:
            raise
        except (TypeError, ValueError):
            raise _ImportErr(col, "باید عدد باشد")
    if min_val is not None and n < min_val:
        raise _ImportErr(col, f"باید >= {min_val} باشد")
    return n


def _opt_bool01(rec: dict, col: str, default: int = 0) -> int:
    v = rec.get(col)
    if v is None or (isinstance(v, str) and v.strip() == ""):
        return default
    if isinstance(v, bool):
        return 1 if v else 0
    try:
        n = int(v)
    except (TypeError, ValueError):
        raise _ImportErr(col, "باید 0 یا 1 باشد")
    if n not in (0, 1):
        raise _ImportErr(col, "باید 0 یا 1 باشد")
    return n


def _validate_minute_grid(value: Any, field: str = "time") -> int:
    v = int(value)
    if v < 0:
        raise ValueError(f"{field}: مقدار منفی مجاز نیست ({v})")
    if v % MINUTE_GRID != 0:
        raise ValueError(
            f"{field}: {v} دقیقه معتبر نیست — باید مضرب {MINUTE_GRID} باشد"
        )
    return v


def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", str(password).encode("utf-8"), salt.encode("utf-8"), 120000
    )
    return f"pbkdf2$120000${salt}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        algo, iterations, salt, digest = str(stored).split("$", 3)
        if algo != "pbkdf2":
            return False
        expected = hashlib.pbkdf2_hmac(
            "sha256", str(password).encode("utf-8"),
            salt.encode("utf-8"), int(iterations),
        ).hex()
        return hmac.compare_digest(expected, digest)
    except (ValueError, TypeError):
        return False


def time_to_min(value: Any) -> int | None:
    if value is None or value == "":
        return None
    if isinstance(value, int):
        return value
    parts = str(value).strip().split(":")
    h = int(parts[0]) if parts and parts[0] else 0
    m = int(parts[1]) if len(parts) > 1 and parts[1] else 0
    return h * 60 + m


def merge_intervals(intervals: Iterable[tuple[int, int]]) -> list[tuple[int, int]]:
    items = [tuple(x) for x in intervals]
    if not items:
        return []
    items.sort()
    merged = [list(items[0])]
    for s, e in items[1:]:
        if s <= merged[-1][1]:
            if e > merged[-1][1]:
                merged[-1][1] = e
        else:
            merged.append([s, e])
    return [(s, e) for s, e in merged]


def _parse_major_codes(value: Any) -> list[str]:
    if isinstance(value, list):
        return [str(x) for x in value if str(x).strip()]
    try:
        data = json.loads(value or "[]")
        if isinstance(data, list):
            return [str(x) for x in data if str(x).strip()]
    except Exception:
        pass
    return []


def _normalize_majors(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        value = [value]
    out: list[str] = []
    try:
        iterator = list(value)
    except TypeError:
        return []
    for item in iterator:
        s = str(item or "").strip()
        if s and s not in out:
            out.append(s)
    return out


def _setup_row_to_dict(row: dict) -> dict:
    out = dict(row)
    try:
        parsed = json.loads(row.get("parallel_with") or "[]")
        out["parallel_with"] = parsed if isinstance(parsed, list) else []
    except Exception:
        out["parallel_with"] = []
    return out


def _read_excel_with_headers(
    path: str | Path, kind: str | None = None,
) -> tuple[list[dict], list[str]]:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"فایل «{path}» یافت نشد")
    wb = load_workbook(str(p), data_only=True)
    ws = wb.active
    if ws is None:
        return [], []
    rows = list(ws.iter_rows(values_only=True))
    if not rows:
        return [], []
    lookup = _header_lookup(kind) if kind in _HEADER_TABLES else {}
    headers = [
        lookup.get(_norm_header(h), str(h).strip() if h is not None else "")
        for h in rows[0]
    ]
    result: list[dict] = []
    for idx, row in enumerate(rows[1:], start=2):
        if all(v is None or (isinstance(v, str) and v.strip() == "") for v in row):
            continue
        rec: dict = {"_row": idx}
        for i, h in enumerate(headers):
            if not h:
                continue
            rec[h] = row[i] if i < len(row) else None
        result.append(rec)
    return result, headers


def _read_excel(path: str | Path, kind: str | None = None) -> list[dict]:
    records, _headers = _read_excel_with_headers(path, kind)
    return records


def _write_excel(
    path: str | Path, headers: list[str], rows: list[dict],
    fields: list[str] | None = None,
) -> None:
    p = Path(path)
    if str(p.parent) and str(p.parent) != "." and not p.parent.exists():
        p.parent.mkdir(parents=True, exist_ok=True)
    keys = list(fields) if fields else list(headers)
    wb = Workbook()
    ws = wb.active
    ws.append(list(headers))
    for r in rows:
        ws.append([r.get(k) for k in keys])
    wb.save(str(p))


SCHEMA_DDL = """
CREATE TABLE IF NOT EXISTS majors (
    code        TEXT PRIMARY KEY,
    name        TEXT NOT NULL,
    degree      TEXT NOT NULL DEFAULT '',
    term_count  INTEGER NOT NULL DEFAULT 0 CHECK(term_count >= 0),
    faculty_code TEXT NOT NULL DEFAULT '',
    province    TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS room_types (
    code        TEXT PRIMARY KEY,
    name        TEXT NOT NULL DEFAULT '',
    facilities  TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS courses (
    major_code       TEXT NOT NULL,
    code             TEXT NOT NULL,
    name             TEXT NOT NULL,
    theory_units     INTEGER NOT NULL DEFAULT 0 CHECK(theory_units >= 0),
    practical_units  INTEGER NOT NULL DEFAULT 0 CHECK(practical_units >= 0),
    session_minutes  INTEGER NOT NULL DEFAULT 0 CHECK(session_minutes >= 0),
    term             INTEGER NOT NULL DEFAULT 1 CHECK(term >= 1),
    course_type      TEXT NOT NULL DEFAULT '',
    room_type_code   TEXT,
    theory_hours     INTEGER NOT NULL DEFAULT 0,
    practical_hours  INTEGER NOT NULL DEFAULT 0,
    is_optional      INTEGER NOT NULL DEFAULT 0,
    prerequisites    TEXT NOT NULL DEFAULT '',
    prerequisite_codes TEXT NOT NULL DEFAULT '',
    corequisites     TEXT NOT NULL DEFAULT '',
    corequisite_codes TEXT NOT NULL DEFAULT '',
    min_term_passed  INTEGER NOT NULL DEFAULT 0,
    min_units_passed INTEGER NOT NULL DEFAULT 0,
    course_basket    TEXT NOT NULL DEFAULT '',
    non_same_term_basket TEXT NOT NULL DEFAULT '',
    suggested_term   INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (major_code, code),
    FOREIGN KEY (major_code)     REFERENCES majors(code)     ON DELETE CASCADE,
    FOREIGN KEY (room_type_code) REFERENCES room_types(code) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS professors (
    code         TEXT PRIMARY KEY,
    name         TEXT NOT NULL,
    national_id  TEXT NOT NULL DEFAULT '',
    phone        TEXT NOT NULL DEFAULT '',
    degree       TEXT NOT NULL DEFAULT '',
    collaboration_type TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS faculties (
    code     TEXT PRIMARY KEY,
    name     TEXT NOT NULL,
    location TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS buildings (
    code          TEXT PRIMARY KEY,
    faculty_code  TEXT NOT NULL,
    name          TEXT NOT NULL,
    FOREIGN KEY (faculty_code) REFERENCES faculties(code) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS rooms (
    code            TEXT PRIMARY KEY,
    building_code   TEXT NOT NULL,
    room_type_code  TEXT,
    FOREIGN KEY (building_code)  REFERENCES buildings(code)  ON DELETE CASCADE,
    FOREIGN KEY (room_type_code) REFERENCES room_types(code) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS professor_courses (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    professor_code  TEXT NOT NULL,
    course_code     TEXT NOT NULL,
    FOREIGN KEY (professor_code) REFERENCES professors(code) ON DELETE CASCADE,
    UNIQUE(professor_code, course_code)
);

CREATE TABLE IF NOT EXISTS professor_majors (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    professor_code  TEXT NOT NULL,
    major_code      TEXT NOT NULL,
    FOREIGN KEY (professor_code) REFERENCES professors(code) ON DELETE CASCADE,
    UNIQUE(professor_code, major_code)
);

CREATE TABLE IF NOT EXISTS users (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    username      TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role          TEXT NOT NULL DEFAULT 'reporter',
    full_name     TEXT NOT NULL DEFAULT '',
    major_codes   TEXT NOT NULL DEFAULT '[]',
    created_at    TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS professor_free_times (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    professor_code  TEXT NOT NULL,
    day             INTEGER NOT NULL CHECK(day BETWEEN 0 AND 5),
    start_min       INTEGER NOT NULL CHECK(start_min >= 0),
    end_min         INTEGER NOT NULL CHECK(end_min > start_min),
    FOREIGN KEY (professor_code) REFERENCES professors(code) ON DELETE CASCADE,
    UNIQUE(professor_code, day, start_min, end_min)
);

CREATE TABLE IF NOT EXISTS room_free_times (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    room_code   TEXT NOT NULL,
    day         INTEGER NOT NULL CHECK(day BETWEEN 0 AND 5),
    start_min   INTEGER NOT NULL CHECK(start_min >= 0),
    end_min     INTEGER NOT NULL CHECK(end_min > start_min),
    FOREIGN KEY (room_code) REFERENCES rooms(code) ON DELETE CASCADE,
    UNIQUE(room_code, day, start_min, end_min)
);

CREATE TABLE IF NOT EXISTS course_setups (
    id             INTEGER PRIMARY KEY AUTOINCREMENT,
    course_code    TEXT NOT NULL,
    major_code     TEXT NOT NULL,
    term           INTEGER NOT NULL,
    num_offerings  INTEGER NOT NULL DEFAULT 1,
    parallel_with  TEXT NOT NULL DEFAULT '[]',
    UNIQUE(course_code, major_code, term)
);

CREATE TABLE IF NOT EXISTS schedule_snapshots (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT NOT NULL,
    created_at  TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    payload     TEXT NOT NULL
);
"""

INDEX_DDL = """
CREATE INDEX IF NOT EXISTS idx_courses_major          ON courses(major_code);
CREATE INDEX IF NOT EXISTS idx_courses_term           ON courses(term);
CREATE INDEX IF NOT EXISTS idx_courses_major_term     ON courses(major_code, term);
CREATE INDEX IF NOT EXISTS idx_courses_room_type      ON courses(room_type_code);
CREATE INDEX IF NOT EXISTS idx_buildings_faculty      ON buildings(faculty_code);
CREATE INDEX IF NOT EXISTS idx_rooms_building         ON rooms(building_code);
CREATE INDEX IF NOT EXISTS idx_rooms_type             ON rooms(room_type_code);
CREATE INDEX IF NOT EXISTS idx_pc_professor           ON professor_courses(professor_code);
CREATE INDEX IF NOT EXISTS idx_pc_course              ON professor_courses(course_code);
CREATE INDEX IF NOT EXISTS idx_pm_professor           ON professor_majors(professor_code);
CREATE INDEX IF NOT EXISTS idx_pm_major               ON professor_majors(major_code);
CREATE INDEX IF NOT EXISTS idx_users_username         ON users(username);
CREATE INDEX IF NOT EXISTS idx_pft_professor          ON professor_free_times(professor_code);
CREATE INDEX IF NOT EXISTS idx_pft_day                ON professor_free_times(day);
CREATE INDEX IF NOT EXISTS idx_rft_room               ON room_free_times(room_code);
CREATE INDEX IF NOT EXISTS idx_rft_day                ON room_free_times(day);
CREATE INDEX IF NOT EXISTS idx_cs_course              ON course_setups(course_code);
CREATE INDEX IF NOT EXISTS idx_cs_major_term          ON course_setups(major_code, term);
"""


class DBManager:
    def __init__(self, db_path: str | Path):
        self.db_path = str(db_path)
        self._lock = threading.RLock()
        self._conn: sqlite3.Connection | None = None

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(
            self.db_path,
            check_same_thread=False,
            isolation_level=None,
            timeout=15.0,
        )
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("PRAGMA journal_mode = WAL")
        conn.execute("PRAGMA synchronous = NORMAL")
        return conn

    def _get_conn(self) -> sqlite3.Connection:
        if self._conn is None:
            self._conn = self._connect()
        return self._conn

    def _table_exists(self, conn: sqlite3.Connection, table: str) -> bool:
        row = conn.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table' AND name = ?",
            (table,),
        ).fetchone()
        return row is not None

    def _column_names(self, conn: sqlite3.Connection, table: str) -> list[str]:
        if not self._table_exists(conn, table):
            return []
        rows = conn.execute(f"PRAGMA table_info({table})").fetchall()
        return [r["name"] for r in rows]

    def _table_ddl(self, table: str, new_name: str) -> str:
        pattern = re.compile(
            r"CREATE TABLE IF NOT EXISTS\s+" + re.escape(table) + r"\s*\("
        )
        match = pattern.search(SCHEMA_DDL)
        if match is None:
            raise ValueError(f"schema definition for {table} not found")
        end = SCHEMA_DDL.find("\n);", match.end())
        if end < 0:
            raise ValueError(f"schema definition for {table} is incomplete")
        statement = SCHEMA_DDL[match.start():end + 3]
        return statement.replace(
            f"CREATE TABLE IF NOT EXISTS {table}",
            f"CREATE TABLE {new_name}",
            1,
        )

    def _purge_legacy_general(self, conn: sqlite3.Connection) -> None:
        removed_courses = 0
        removed_majors = 0
        if "is_general" in self._column_names(conn, "courses"):
            removed_courses = conn.execute(
                "DELETE FROM courses WHERE is_general = 1"
            ).rowcount
        if "is_general" in self._column_names(conn, "majors"):
            removed_majors = conn.execute(
                "DELETE FROM majors WHERE is_general = 1"
            ).rowcount
        self.migration_report["removed_general_courses"] = removed_courses
        self.migration_report["removed_general_majors"] = removed_majors
        if removed_courses or removed_majors:
            _logger.info(
                "removed obsolete general-course data: majors=%d courses=%d",
                removed_majors, removed_courses,
            )

    def _drop_legacy_columns(self, conn: sqlite3.Connection) -> None:
        obsolete = (
            ("majors", ("is_general",)),
            ("courses", ("is_general", "unit_type", "exam_date", "national_group")),
            ("rooms", ("capacity",)),
        )
        pending: list[tuple[str, tuple[str, ...]]] = []
        for table, columns in obsolete:
            existing = self._column_names(conn, table)
            if any(col in existing for col in columns):
                pending.append((table, columns))
        if not pending:
            return

        conn.execute("PRAGMA foreign_keys = OFF")
        try:
            conn.execute("BEGIN")
            for table, columns in pending:
                keep = [c for c in self._column_names(conn, table) if c not in columns]
                if not keep:
                    continue
                temp_name = f"{table}__migrating"
                conn.execute(f'DROP TABLE IF EXISTS "{temp_name}"')
                conn.execute(self._table_ddl(table, temp_name))
                column_sql = ", ".join(f'"{c}"' for c in keep)
                conn.execute(
                    f'INSERT INTO "{temp_name}" ({column_sql}) '
                    f'SELECT {column_sql} FROM "{table}"'
                )
                conn.execute(f'DROP TABLE "{table}"')
                conn.execute(f'ALTER TABLE "{temp_name}" RENAME TO "{table}"')
            conn.execute("COMMIT")
        except Exception:
            try:
                conn.execute("ROLLBACK")
            except Exception:
                pass
            raise
        finally:
            conn.execute("PRAGMA foreign_keys = ON")

        conn.executescript(INDEX_DDL)
        problems = conn.execute("PRAGMA foreign_key_check").fetchall()
        if problems:
            _logger.warning(
                "foreign key check reported %d problem(s) after migration",
                len(problems),
            )
        self.migration_report["dropped_columns"] = [
            f"{table}.{column}"
            for table, columns in pending
            for column in columns
        ]

    def _rebuild_legacy_courses(self, conn: sqlite3.Connection) -> None:
        if not self._table_exists(conn, "courses"):
            return
        info = conn.execute("PRAGMA table_info(courses)").fetchall()
        pk_columns = [r["name"] for r in info if r["pk"]]
        if pk_columns != ["code"]:
            return

        conn.execute("PRAGMA foreign_keys = OFF")
        try:
            conn.execute("BEGIN")
            for table in ("professor_courses", "course_setups", "courses"):
                if not self._table_exists(conn, table):
                    continue
                old_columns = self._column_names(conn, table)
                temp_name = f"{table}__dros"
                conn.execute(f'DROP TABLE IF EXISTS "{temp_name}"')
                conn.execute(self._table_ddl(table, temp_name))
                new_columns = self._column_names(conn, temp_name)
                keep = [c for c in new_columns if c in old_columns]
                if keep:
                    column_sql = ", ".join(f'"{c}"' for c in keep)
                    conn.execute(
                        f'INSERT INTO "{temp_name}" ({column_sql}) '
                        f'SELECT {column_sql} FROM "{table}"'
                    )
                conn.execute(f'DROP TABLE "{table}"')
                conn.execute(f'ALTER TABLE "{temp_name}" RENAME TO "{table}"')
            conn.execute("COMMIT")
        except Exception:
            try:
                conn.execute("ROLLBACK")
            except Exception:
                pass
            raise
        finally:
            conn.execute("PRAGMA foreign_keys = ON")

        conn.executescript(INDEX_DDL)
        self.migration_report["rebuilt_legacy_courses"] = True

    def _migrate(self, conn: sqlite3.Connection) -> None:
        self.migration_report = {
            "added_optional_column": False,
            "removed_general_majors": 0,
            "removed_general_courses": 0,
            "dropped_columns": [],
            "rebuilt_legacy_courses": False,
        }

        self._rebuild_legacy_courses(conn)

        for table, column, ddl in (
            ("majors", "faculty_code", "TEXT NOT NULL DEFAULT ''"),
            ("majors", "province", "TEXT NOT NULL DEFAULT ''"),
            ("courses", "theory_hours", "INTEGER NOT NULL DEFAULT 0"),
            ("courses", "practical_hours", "INTEGER NOT NULL DEFAULT 0"),
            ("courses", "corequisites", "TEXT NOT NULL DEFAULT ''"),
            ("courses", "corequisite_codes", "TEXT NOT NULL DEFAULT ''"),
            ("professors", "collaboration_type", "TEXT NOT NULL DEFAULT ''"),
        ):
            if column in self._column_names(conn, table):
                continue
            try:
                conn.execute(f"ALTER TABLE {table} ADD COLUMN {column} {ddl}")
            except Exception as exc:
                _logger.warning("migration failed for %s.%s: %s", table, column, exc)

        if "is_optional" not in self._column_names(conn, "courses"):
            try:
                conn.execute(
                    "ALTER TABLE courses ADD COLUMN is_optional INTEGER NOT NULL DEFAULT 0"
                )
                self.migration_report["added_optional_column"] = True
            except Exception as exc:
                _logger.warning("migration failed for courses.is_optional: %s", exc)

        self._purge_legacy_general(conn)
        self._drop_legacy_columns(conn)
        self._ensure_default_admin(conn)

    def _ensure_default_admin(self, conn: sqlite3.Connection) -> None:
        try:
            row = conn.execute("SELECT COUNT(*) AS n FROM users").fetchone()
            if row is not None and int(row["n"]) > 0:
                return
            conn.execute(
                "INSERT INTO users(username, password_hash, role, full_name, major_codes) "
                "VALUES (?, ?, ?, ?, ?)",
                ("admin", hash_password("admin"), "admin", "مدیر کل", "[]"),
            )
            _logger.info("default admin user created")
        except Exception as exc:
            _logger.warning("could not ensure default admin: %s", exc)

    def initialize(self) -> dict:
        with self._lock:
            conn = self._get_conn()
            conn.executescript(SCHEMA_DDL)
            conn.executescript(INDEX_DDL)
            self._migrate(conn)
            _logger.debug("schema initialized at %s", self.db_path)
            return {
                "ok": True,
                "path": self.db_path,
                "migration": dict(getattr(self, "migration_report", {})),
            }

    init_schema = initialize
    ensure_schema = initialize

    def close(self) -> None:
        with self._lock:
            if self._conn is not None:
                try:
                    self._conn.close()
                except Exception:
                    pass
                self._conn = None

    def _tx(self, sql: str, params: tuple = ()) -> int:
        with self._lock:
            conn = self._get_conn()
            with conn:
                cur = conn.execute(sql, params)
                return cur.rowcount

    def _tx_many(self, sql: str, seq: Iterable[tuple]) -> int:
        with self._lock:
            conn = self._get_conn()
            with conn:
                cur = conn.executemany(sql, seq)
                return cur.rowcount

    def _rows(self, sql: str, params: tuple = ()) -> list[dict]:
        with self._lock:
            conn = self._get_conn()
            rows = conn.execute(sql, params).fetchall()
            return [dict(r) for r in rows]

    def _row(self, sql: str, params: tuple = ()) -> dict | None:
        with self._lock:
            conn = self._get_conn()
            row = conn.execute(sql, params).fetchone()
            return dict(row) if row else None

    def _scalar(self, sql: str, params: tuple = ()) -> Any:
        with self._lock:
            conn = self._get_conn()
            row = conn.execute(sql, params).fetchone()
            return row[0] if row else None

    def list_majors(self) -> list[dict]:
        return self._rows("SELECT * FROM majors ORDER BY code")

    def get_major(self, code: str) -> dict | None:
        return self._row("SELECT * FROM majors WHERE code = ?", (code,))

    def create_major(self, data: dict) -> dict:
        self._tx(
            """INSERT INTO majors
               (code, name, degree, term_count, faculty_code, province)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (
                data["code"], data["name"], data.get("degree", ""),
                int(data.get("term_count", 0)),
                str(data.get("faculty_code", "") or ""),
                str(data.get("province", "") or ""),
            ),
        )
        return self.get_major(data["code"]) or {}

    def update_major(self, code: str, data: dict) -> dict:
        fields, params = [], []
        for key in ("name", "degree", "term_count", "faculty_code", "province"):
            if key in data:
                fields.append(f"{key} = ?")
                if key == "term_count":
                    params.append(int(data[key]))
                else:
                    params.append(data[key])
        if fields:
            params.append(code)
            self._tx(f"UPDATE majors SET {', '.join(fields)} WHERE code = ?", tuple(params))
        return self.get_major(code) or {}

    def delete_major(self, code: str) -> bool:
        with self._lock:
            conn = self._get_conn()
            with conn:
                conn.execute(
                    "DELETE FROM course_setups WHERE major_code = ?", (code,)
                )
                # remove professor->course links that belong to this major
                conn.execute(
                    """DELETE FROM professor_courses
                       WHERE course_code IN (
                           SELECT code FROM courses WHERE major_code = ?
                       )""",
                    (code,),
                )
                # remove the professor->major relation itself
                conn.execute(
                    "DELETE FROM professor_majors WHERE major_code = ?", (code,)
                )
                cur = conn.execute("DELETE FROM majors WHERE code = ?", (code,))
                return cur.rowcount > 0

    def list_room_types(self) -> list[dict]:
        return self._rows("SELECT * FROM room_types ORDER BY code")

    def get_room_type(self, code: str) -> dict | None:
        return self._row("SELECT * FROM room_types WHERE code = ?", (code,))

    def create_room_type(self, data: dict) -> dict:
        self._tx(
            "INSERT INTO room_types(code, name, facilities) VALUES (?, ?, ?)",
            (data["code"], data.get("name", ""), data.get("facilities", "")),
        )
        return self.get_room_type(data["code"]) or {}

    def update_room_type(self, code: str, data: dict) -> dict:
        fields, params = [], []
        for key in ("name", "facilities"):
            if key in data:
                fields.append(f"{key} = ?")
                params.append(data[key])
        if fields:
            params.append(code)
            self._tx(f"UPDATE room_types SET {', '.join(fields)} WHERE code = ?", tuple(params))
        return self.get_room_type(code) or {}

    def delete_room_type(self, code: str) -> bool:
        return self._tx("DELETE FROM room_types WHERE code = ?", (code,)) > 0

    def list_courses(self, major_code: str | None = None, term: int | None = None) -> list[dict]:
        sql = "SELECT * FROM courses WHERE 1=1"
        params: list = []
        if major_code is not None:
            sql += " AND major_code = ?"
            params.append(major_code)
        if term is not None:
            sql += " AND term = ?"
            params.append(int(term))
        sql += " ORDER BY major_code, term, code"
        return self._rows(sql, tuple(params))

    def get_course(self, code: str, major_code: str | None = None) -> dict | None:
        if major_code:
            return self._row(
                "SELECT * FROM courses WHERE major_code = ? AND code = ?",
                (str(major_code), code),
            )
        return self._row(
            "SELECT * FROM courses WHERE code = ? ORDER BY major_code LIMIT 1",
            (code,),
        )

    def create_course(self, data: dict) -> dict:
        code = data["code"]
        major_code = data["major_code"]
        term = int(data.get("term", 1))
        session_minutes = _validate_minute_grid(
            int(data.get("session_minutes", 0)), "session_minutes"
        )

        if term < 1:
            raise ValueError("term باید >= 1 باشد")

        major = self.get_major(major_code)
        if major is None:
            raise ValueError(f"رشته «{major_code}» وجود ندارد")

        term_count = int(major.get("term_count") or 0)
        if term_count and term > term_count:
            raise ValueError(
                f"ترم {term} از تعداد ترم‌های رشته «{major_code}» "
                f"({term_count}) بیشتر است"
            )

        self._tx(
            """INSERT INTO courses
               (major_code, code, name, theory_units, practical_units,
                session_minutes, term, course_type, room_type_code,
                theory_hours, practical_hours, is_optional,
                prerequisites, prerequisite_codes,
                corequisites, corequisite_codes,
                min_term_passed, min_units_passed, course_basket,
                non_same_term_basket, suggested_term)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                major_code, code, data["name"],
                int(data.get("theory_units", 0)),
                int(data.get("practical_units", 0)),
                session_minutes,
                term,
                data.get("course_type", ""),
                data.get("room_type_code") or None,
                int(data.get("theory_hours", 0)),
                int(data.get("practical_hours", 0)),
                int(data.get("is_optional", 0)),
                str(data.get("prerequisites", "") or ""),
                str(data.get("prerequisite_codes", "") or ""),
                str(data.get("corequisites", "") or ""),
                str(data.get("corequisite_codes", "") or ""),
                int(data.get("min_term_passed", 0) or 0),
                int(data.get("min_units_passed", 0) or 0),
                str(data.get("course_basket", "") or ""),
                str(data.get("non_same_term_basket", "") or ""),
                int(data.get("suggested_term", 0) or 0),
            ),
        )
        return self.get_course(code, major_code) or {}

    def update_course(
        self, code: str, data: dict, major_code: str | None = None,
    ) -> dict:
        existing = self.get_course(code, major_code)
        if existing is None:
            raise ValueError(f"درس «{code}» وجود ندارد")

        int_fields = {
            "theory_units", "practical_units", "session_minutes", "term",
            "theory_hours", "practical_hours", "is_optional",
            "min_term_passed", "min_units_passed", "suggested_term",
        }

        eff_major = str(data.get("major_code", existing["major_code"]))
        eff_term = int(data.get("term", existing["term"]))
        eff_session = int(data.get("session_minutes", existing["session_minutes"]))

        _validate_minute_grid(eff_session, "session_minutes")
        if eff_term < 1:
            raise ValueError("term باید >= 1 باشد")

        major = self.get_major(eff_major)
        if major is None:
            raise ValueError(f"رشته «{eff_major}» وجود ندارد")

        term_count = int(major.get("term_count") or 0)
        if term_count and eff_term > term_count:
            raise ValueError(
                f"ترم {eff_term} از تعداد ترم‌های رشته «{eff_major}» "
                f"({term_count}) بیشتر است"
            )

        fields, params = [], []
        for key in (
            "name", "major_code", "theory_units", "practical_units",
            "session_minutes", "term", "course_type", "room_type_code",
            "theory_hours", "practical_hours", "is_optional", "prerequisites",
            "prerequisite_codes", "corequisites", "corequisite_codes",
            "min_term_passed", "min_units_passed", "course_basket",
            "non_same_term_basket", "suggested_term",
        ):
            if key in data:
                fields.append(f"{key} = ?")
                val = data[key]
                if key in int_fields:
                    val = int(val)
                elif key == "room_type_code" and not val:
                    val = None
                params.append(val)
        if fields:
            params.append(existing["major_code"])
            params.append(code)
            self._tx(
                f"UPDATE courses SET {', '.join(fields)} "
                f"WHERE major_code = ? AND code = ?",
                tuple(params),
            )
        return self.get_course(code, eff_major) or {}

    def delete_course(self, code: str, major_code: str | None = None) -> bool:
        existing = self.get_course(code, major_code)
        if existing is None:
            return False
        target_major = existing["major_code"]
        with self._lock:
            conn = self._get_conn()
            with conn:
                conn.execute(
                    "DELETE FROM course_setups WHERE major_code = ? AND course_code = ?",
                    (target_major, code),
                )
                cur = conn.execute(
                    "DELETE FROM courses WHERE major_code = ? AND code = ?",
                    (target_major, code),
                )
                return cur.rowcount > 0

    def get_courses_for_major_terms(self, major_codes: list[str], terms: list[int]) -> list[dict]:
        if not major_codes or not terms:
            return []
        mc_ph = ",".join("?" * len(major_codes))
        tm_ph = ",".join("?" * len(terms))
        sql = (
            f"SELECT * FROM courses "
            f"WHERE major_code IN ({mc_ph}) AND term IN ({tm_ph}) "
            f"ORDER BY major_code, term, code"
        )
        params = list(major_codes) + [int(t) for t in terms]
        return self._rows(sql, tuple(params))

    def list_professors(self) -> list[dict]:
        return self._rows("SELECT * FROM professors ORDER BY code")

    def get_professor(self, code: str) -> dict | None:
        return self._row("SELECT * FROM professors WHERE code = ?", (code,))

    def create_professor(self, data: dict) -> dict:
        self._tx(
            """INSERT INTO professors
               (code, name, national_id, phone, degree, collaboration_type)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (
                data["code"], data["name"],
                data.get("national_id", ""),
                data.get("phone", ""),
                data.get("degree", ""),
                str(data.get("collaboration_type", "") or ""),
            ),
        )
        return self.get_professor(data["code"]) or {}

    def update_professor(self, code: str, data: dict) -> dict:
        fields, params = [], []
        for key in ("name", "national_id", "phone", "degree", "collaboration_type"):
            if key in data:
                fields.append(f"{key} = ?")
                params.append(data[key])
        if fields:
            params.append(code)
            self._tx(f"UPDATE professors SET {', '.join(fields)} WHERE code = ?", tuple(params))
        return self.get_professor(code) or {}

    def delete_professor(self, code: str) -> bool:
        return self._tx("DELETE FROM professors WHERE code = ?", (code,)) > 0

    def list_faculties(self) -> list[dict]:
        return self._rows("SELECT * FROM faculties ORDER BY code")

    def get_faculty(self, code: str) -> dict | None:
        return self._row("SELECT * FROM faculties WHERE code = ?", (code,))

    def create_faculty(self, data: dict) -> dict:
        self._tx(
            "INSERT INTO faculties(code, name, location) VALUES (?, ?, ?)",
            (data["code"], data["name"], data.get("location", "")),
        )
        return self.get_faculty(data["code"]) or {}

    def update_faculty(self, code: str, data: dict) -> dict:
        fields, params = [], []
        for key in ("name", "location"):
            if key in data:
                fields.append(f"{key} = ?")
                params.append(data[key])
        if fields:
            params.append(code)
            self._tx(f"UPDATE faculties SET {', '.join(fields)} WHERE code = ?", tuple(params))
        return self.get_faculty(code) or {}

    def delete_faculty(self, code: str) -> bool:
        return self._tx("DELETE FROM faculties WHERE code = ?", (code,)) > 0

    def list_buildings(self, faculty_code: str | None = None) -> list[dict]:
        if faculty_code:
            return self._rows(
                "SELECT * FROM buildings WHERE faculty_code = ? ORDER BY code",
                (faculty_code,),
            )
        return self._rows("SELECT * FROM buildings ORDER BY code")

    def get_building(self, code: str) -> dict | None:
        return self._row("SELECT * FROM buildings WHERE code = ?", (code,))

    def create_building(self, data: dict) -> dict:
        self._tx(
            "INSERT INTO buildings(code, faculty_code, name) VALUES (?, ?, ?)",
            (data["code"], data["faculty_code"], data["name"]),
        )
        return self.get_building(data["code"]) or {}

    def update_building(self, code: str, data: dict) -> dict:
        fields, params = [], []
        for key in ("faculty_code", "name"):
            if key in data:
                fields.append(f"{key} = ?")
                params.append(data[key])
        if fields:
            params.append(code)
            self._tx(f"UPDATE buildings SET {', '.join(fields)} WHERE code = ?", tuple(params))
        return self.get_building(code) or {}

    def delete_building(self, code: str) -> bool:
        return self._tx("DELETE FROM buildings WHERE code = ?", (code,)) > 0

    def list_rooms(self, building_code: str | None = None) -> list[dict]:
        if building_code:
            return self._rows(
                "SELECT * FROM rooms WHERE building_code = ? ORDER BY code",
                (building_code,),
            )
        return self._rows("SELECT * FROM rooms ORDER BY code")

    def get_room(self, code: str) -> dict | None:
        return self._row("SELECT * FROM rooms WHERE code = ?", (code,))

    def create_room(self, data: dict) -> dict:
        self._tx(
            """INSERT INTO rooms(code, building_code, room_type_code)
               VALUES (?, ?, ?)""",
            (
                data["code"], data["building_code"],
                data.get("room_type_code") or None,
            ),
        )
        return self.get_room(data["code"]) or {}

    def update_room(self, code: str, data: dict) -> dict:
        fields, params = [], []
        for key in ("building_code", "room_type_code"):
            if key in data:
                fields.append(f"{key} = ?")
                val = data[key]
                if key == "room_type_code" and not val:
                    val = None
                params.append(val)
        if fields:
            params.append(code)
            self._tx(f"UPDATE rooms SET {', '.join(fields)} WHERE code = ?", tuple(params))
        return self.get_room(code) or {}

    def delete_room(self, code: str) -> bool:
        return self._tx("DELETE FROM rooms WHERE code = ?", (code,)) > 0

    def list_professor_courses(self, professor_code: str | None = None,
                                course_code: str | None = None) -> list[dict]:
        sql = "SELECT * FROM professor_courses WHERE 1=1"
        params: list = []
        if professor_code is not None:
            sql += " AND professor_code = ?"
            params.append(professor_code)
        if course_code is not None:
            sql += " AND course_code = ?"
            params.append(course_code)
        sql += " ORDER BY professor_code, course_code"
        return self._rows(sql, tuple(params))

    def add_professor_course(self, professor_code: str, course_code: str) -> bool:
        try:
            self._tx(
                "INSERT OR IGNORE INTO professor_courses(professor_code, course_code) VALUES (?, ?)",
                (professor_code, course_code),
            )
            return True
        except sqlite3.IntegrityError:
            return False

    def remove_professor_course(self, professor_code: str, course_code: str) -> bool:
        return self._tx(
            "DELETE FROM professor_courses WHERE professor_code = ? AND course_code = ?",
            (professor_code, course_code),
        ) > 0

    def set_professor_courses(self, professor_code: str, course_codes: list[str]) -> int:
        allowed_majors = set(self.list_professor_majors(professor_code))
        selected = list(course_codes or [])
        if allowed_majors:
            course_majors = {}
            for row in self._rows("SELECT code, major_code FROM courses"):
                course_majors.setdefault(row["code"], set()).add(row["major_code"])
            selected = [
                c for c in selected
                if course_majors.get(c) and course_majors[c] & allowed_majors
            ]
        with self._lock:
            conn = self._get_conn()
            with conn:
                conn.execute(
                    "DELETE FROM professor_courses WHERE professor_code = ?",
                    (professor_code,),
                )
                if selected:
                    conn.executemany(
                        "INSERT OR IGNORE INTO professor_courses(professor_code, course_code) VALUES (?, ?)",
                        [(professor_code, c) for c in selected],
                    )
        return len(selected)

    def list_users(self) -> list[dict]:
        return self._rows(
            "SELECT id, username, role, full_name, major_codes, created_at "
            "FROM users ORDER BY id"
        )

    def get_user(self, username: str) -> dict | None:
        return self._row("SELECT * FROM users WHERE username = ?", (username,))

    def get_user_by_id(self, user_id: int) -> dict | None:
        return self._row("SELECT * FROM users WHERE id = ?", (int(user_id),))

    def authenticate(self, username: str, password: str) -> dict | None:
        row = self.get_user(str(username or "").strip())
        if row is None:
            return None
        if not verify_password(password or "", row.get("password_hash", "")):
            return None
        return {
            "id": row["id"],
            "username": row["username"],
            "role": row["role"],
            "full_name": row["full_name"],
            "major_codes": _parse_major_codes(row.get("major_codes")),
        }

    def create_user(self, data: dict) -> dict:
        username = str(data.get("username") or "").strip()
        password = str(data.get("password") or "")
        if not username:
            raise ValueError("نام کاربری الزامی است")
        if not password:
            raise ValueError("رمز عبور الزامی است")
        self._tx(
            "INSERT INTO users(username, password_hash, role, full_name, major_codes) "
            "VALUES (?, ?, ?, ?, ?)",
            (
                username, hash_password(password),
                str(data.get("role") or "reporter"),
                str(data.get("full_name") or ""),
                json.dumps(_normalize_majors(data.get("major_codes")), ensure_ascii=False),
            ),
        )
        row = self.get_user(username) or {}
        row.pop("password_hash", None)
        row["major_codes"] = _parse_major_codes(row.get("major_codes"))
        return row

    def update_user(self, username: str, data: dict) -> dict:
        existing = self.get_user(username)
        if existing is None:
            raise ValueError("کاربر پیدا نشد")
        fields, params = [], []
        if "password" in data and str(data.get("password") or ""):
            fields.append("password_hash = ?")
            params.append(hash_password(str(data["password"])))
        for key in ("role", "full_name"):
            if key in data:
                fields.append(f"{key} = ?")
                params.append(str(data[key] or ""))
        if "major_codes" in data:
            fields.append("major_codes = ?")
            params.append(json.dumps(
                _normalize_majors(data.get("major_codes")), ensure_ascii=False
            ))
        if fields:
            params.append(username)
            self._tx(
                f"UPDATE users SET {', '.join(fields)} WHERE username = ?",
                tuple(params),
            )
        row = self.get_user(username) or {}
        row.pop("password_hash", None)
        row["major_codes"] = _parse_major_codes(row.get("major_codes"))
        return row

    def delete_user(self, username: str) -> bool:
        if str(username) == "admin":
            raise ValueError("کاربر admin قابل حذف نیست")
        return self._tx("DELETE FROM users WHERE username = ?", (username,)) > 0

    def list_professor_majors(self, professor_code: str) -> list[str]:
        return [
            r["major_code"]
            for r in self._rows(
                "SELECT major_code FROM professor_majors "
                "WHERE professor_code = ? ORDER BY major_code",
                (professor_code,),
            )
        ]

    def get_major_codes_for_courses(self, course_codes: list[str]) -> list[str]:
        if not course_codes:
            return []
        ph = ",".join("?" * len(course_codes))
        rows = self._rows(
            f"SELECT DISTINCT major_code FROM courses WHERE code IN ({ph})",
            tuple(course_codes),
        )
        return [r["major_code"] for r in rows]

    def set_professor_majors(
        self, professor_code: str, major_codes: list[str]
    ) -> list[str]:
        codes: list[str] = []
        valid = {m["code"] for m in self.list_majors()}
        for c in major_codes or []:
            cc = str(c or "").strip()
            if cc and cc in valid and cc not in codes:
                codes.append(cc)
        with self._lock:
            conn = self._get_conn()
            with conn:
                conn.execute(
                    "DELETE FROM professor_majors WHERE professor_code = ?",
                    (professor_code,),
                )
                if codes:
                    conn.executemany(
                        "INSERT OR IGNORE INTO professor_majors(professor_code, major_code) "
                        "VALUES (?, ?)",
                        [(professor_code, c) for c in codes],
                    )
                # drop professor->course links for courses outside allowed majors
                conn.execute(
                    """DELETE FROM professor_courses
                       WHERE professor_code = ? AND course_code NOT IN (
                           SELECT code FROM courses
                       )""",
                    (professor_code,),
                )
                if codes:
                    ph = ",".join("?" * len(codes))
                    conn.execute(
                        f"""DELETE FROM professor_courses
                            WHERE professor_code = ? AND course_code NOT IN (
                                SELECT code FROM courses WHERE major_code IN ({ph})
                            )""",
                        tuple([professor_code] + codes),
                    )
        return codes

    def get_professors_for_course(self, course_code: str) -> list[dict]:
        return self._rows(
            """SELECT p.* FROM professors p
               JOIN professor_courses pc ON pc.professor_code = p.code
               WHERE pc.course_code = ?
               ORDER BY p.code""",
            (course_code,),
        )

    def list_professor_free_times(self, professor_code: str) -> list[dict]:
        rows = self._rows(
            "SELECT * FROM professor_free_times WHERE professor_code = ? ORDER BY day, start_min",
            (professor_code,),
        )
        for r in rows:
            r["start"] = min_to_time(r["start_min"])
            r["end"] = min_to_time(r["end_min"])
            r["day_name"] = DAYS_FA[r["day"]] if 0 <= r["day"] < len(DAYS_FA) else ""
        return rows

    def add_professor_free_time(
        self, professor_code: str, day: int | str,
        start_min: int | str, end_min: int | str,
    ) -> dict:
        day_i = DAY_INDEX[day] if isinstance(day, str) else int(day)
        if not (0 <= day_i < len(DAYS_FA)):
            raise ValueError(f"روز نامعتبر است ({day_i})")

        s = time_to_min(start_min)
        e = time_to_min(end_min)
        if s is None or e is None:
            raise ValueError("بازه زمانی نامعتبر است")
        s = _validate_minute_grid(s, "start")
        e = _validate_minute_grid(e, "end")
        if e <= s:
            raise ValueError("زمان پایان باید بزرگ‌تر از زمان شروع باشد")

        self._tx(
            """INSERT OR IGNORE INTO professor_free_times
               (professor_code, day, start_min, end_min) VALUES (?, ?, ?, ?)""",
            (professor_code, day_i, s, e),
        )
        return {"professor_code": professor_code, "day": day_i, "start_min": s, "end_min": e}

    def delete_professor_free_time(self, relation_id: int) -> bool:
        return self._tx("DELETE FROM professor_free_times WHERE id = ?", (relation_id,)) > 0

    def clear_professor_free_times(self, professor_code: str) -> int:
        return self._tx(
            "DELETE FROM professor_free_times WHERE professor_code = ?",
            (professor_code,),
        )

    def replace_professor_free_times(self, professor_code: str, times: list[dict]) -> int:
        rows: list[tuple] = []
        for t in times:
            try:
                day = DAY_INDEX[t["day"]] if isinstance(t["day"], str) else int(t["day"])
                if not (0 <= day < len(DAYS_FA)):
                    raise ValueError(f"day={day}")
                s = time_to_min(t["start"])
                e = time_to_min(t["end"])
                if s is None or e is None:
                    raise ValueError("start/end نامعتبر")
                s = _validate_minute_grid(s, f"start[{t.get('day')}]")
                e = _validate_minute_grid(e, f"end[{t.get('day')}]")
                if e <= s:
                    raise ValueError("e <= s")
            except (ValueError, KeyError, TypeError) as exc:
                _logger.warning("skipping invalid free-time row: %r (%s)", t, exc)
                continue
            rows.append((professor_code, day, s, e))

        with self._lock:
            conn = self._get_conn()
            with conn:
                conn.execute(
                    "DELETE FROM professor_free_times WHERE professor_code = ?",
                    (professor_code,),
                )
                if rows:
                    conn.executemany(
                        """INSERT INTO professor_free_times
                           (professor_code, day, start_min, end_min) VALUES (?, ?, ?, ?)""",
                        rows,
                    )
        return len(rows)

    def get_professor_free_intervals(self, professor_code: str) -> dict[int, list[tuple[int, int]]]:
        rows = self._rows(
            "SELECT day, start_min, end_min FROM professor_free_times WHERE professor_code = ?",
            (professor_code,),
        )
        grouped: dict[int, list[tuple[int, int]]] = {}
        for r in rows:
            grouped.setdefault(r["day"], []).append((r["start_min"], r["end_min"]))
        return {d: merge_intervals(iv) for d, iv in grouped.items()}

    def list_room_free_times(self, room_code: str) -> list[dict]:
        rows = self._rows(
            "SELECT * FROM room_free_times WHERE room_code = ? ORDER BY day, start_min",
            (room_code,),
        )
        for r in rows:
            r["start"] = min_to_time(r["start_min"])
            r["end"] = min_to_time(r["end_min"])
            r["day_name"] = DAYS_FA[r["day"]] if 0 <= r["day"] < len(DAYS_FA) else ""
        return rows

    def add_room_free_time(
        self, room_code: str, day: int | str,
        start_min: int | str, end_min: int | str,
    ) -> dict:
        day_i = DAY_INDEX[day] if isinstance(day, str) else int(day)
        if not (0 <= day_i < len(DAYS_FA)):
            raise ValueError(f"روز نامعتبر است ({day_i})")
        s = time_to_min(start_min)
        e = time_to_min(end_min)
        if s is None or e is None or e <= s:
            raise ValueError("بازه زمانی نامعتبر است")
        self._tx(
            """INSERT OR IGNORE INTO room_free_times
               (room_code, day, start_min, end_min) VALUES (?, ?, ?, ?)""",
            (room_code, day_i, s, e),
        )
        return {"room_code": room_code, "day": day_i, "start_min": s, "end_min": e}

    def delete_room_free_time(self, relation_id: int) -> bool:
        return self._tx("DELETE FROM room_free_times WHERE id = ?", (relation_id,)) > 0

    def clear_room_free_times(self, room_code: str) -> int:
        return self._tx(
            "DELETE FROM room_free_times WHERE room_code = ?",
            (room_code,),
        )

    def replace_room_free_times(self, room_code: str, times: list[dict]) -> int:
        rows: list[tuple] = []
        for t in times:
            try:
                day = DAY_INDEX[t["day"]] if isinstance(t["day"], str) else int(t["day"])
                if not (0 <= day < len(DAYS_FA)):
                    raise ValueError(f"day={day}")
                s = time_to_min(t["start"])
                e = time_to_min(t["end"])
                if s is None or e is None:
                    raise ValueError("start/end نامعتبر")
                s = _validate_minute_grid(s, f"start[{t.get('day')}]")
                e = _validate_minute_grid(e, f"end[{t.get('day')}]")
                if e <= s:
                    raise ValueError("e <= s")
            except (ValueError, KeyError, TypeError) as exc:
                _logger.warning("skipping invalid free-time row: %r (%s)", t, exc)
                continue
            rows.append((room_code, day, s, e))

        with self._lock:
            conn = self._get_conn()
            with conn:
                conn.execute(
                    "DELETE FROM room_free_times WHERE room_code = ?", (room_code,),
                )
                if rows:
                    conn.executemany(
                        """INSERT INTO room_free_times
                           (room_code, day, start_min, end_min) VALUES (?, ?, ?, ?)""",
                        rows,
                    )
        return len(rows)

    def get_room_free_intervals(self, room_code: str) -> dict[int, list[tuple[int, int]]]:
        rows = self._rows(
            "SELECT day, start_min, end_min FROM room_free_times WHERE room_code = ?",
            (room_code,),
        )
        grouped: dict[int, list[tuple[int, int]]] = {}
        for r in rows:
            grouped.setdefault(r["day"], []).append((r["start_min"], r["end_min"]))
        return {d: merge_intervals(iv) for d, iv in grouped.items()}

    def list_course_setups(self, major_code: str | None = None, term: int | None = None) -> list[dict]:
        sql = "SELECT * FROM course_setups WHERE 1=1"
        params: list = []
        if major_code is not None:
            sql += " AND major_code = ?"
            params.append(major_code)
        if term is not None:
            sql += " AND term = ?"
            params.append(int(term))
        sql += " ORDER BY major_code, term, course_code"
        rows = self._rows(sql, tuple(params))
        return [_setup_row_to_dict(r) for r in rows]

    def get_course_setup(self, course_code: str, major_code: str, term: int) -> dict | None:
        row = self._row(
            "SELECT * FROM course_setups WHERE course_code = ? AND major_code = ? AND term = ?",
            (course_code, major_code, int(term)),
        )
        return _setup_row_to_dict(row) if row else None

    def upsert_course_setup(self, data: dict) -> dict:
        course_code = str(data["course_code"])
        major_code = str(data["major_code"])
        term = int(data["term"])
        num_offerings = int(data.get("num_offerings", 1))
        parallel = data.get("parallel_with", [])
        if isinstance(parallel, str):
            try:
                parallel = json.loads(parallel)
            except Exception:
                parallel = []
        if not isinstance(parallel, list):
            parallel = []
        parallel_json = json.dumps([str(x) for x in parallel], ensure_ascii=False)
        with self._lock:
            conn = self._get_conn()
            with conn:
                conn.execute(
                    """INSERT INTO course_setups
                       (course_code, major_code, term, num_offerings, parallel_with)
                       VALUES (?, ?, ?, ?, ?)
                       ON CONFLICT(course_code, major_code, term) DO UPDATE SET
                       num_offerings = excluded.num_offerings,
                       parallel_with = excluded.parallel_with""",
                    (course_code, major_code, term, num_offerings, parallel_json),
                )
        return self.get_course_setup(course_code, major_code, term) or {}

    def delete_course_setup(self, course_code: str, major_code: str, term: int) -> bool:
        return self._tx(
            "DELETE FROM course_setups WHERE course_code = ? AND major_code = ? AND term = ?",
            (course_code, major_code, int(term)),
        ) > 0

    def replace_course_setups(self, items: list[dict]) -> int:
        prepared: list[tuple] = []
        for item in items:
            parallel = item.get("parallel_with", [])
            if isinstance(parallel, str):
                try:
                    parallel = json.loads(parallel)
                except Exception:
                    parallel = []
            if not isinstance(parallel, list):
                parallel = []
            parallel_json = json.dumps([str(x) for x in parallel], ensure_ascii=False)
            prepared.append((
                str(item["course_code"]),
                str(item["major_code"]),
                int(item["term"]),
                int(item.get("num_offerings", 1)),
                parallel_json,
            ))
        with self._lock:
            conn = self._get_conn()
            try:
                conn.execute("BEGIN")
                conn.execute("DELETE FROM course_setups")
                if prepared:
                    conn.executemany(
                        """INSERT INTO course_setups
                           (course_code, major_code, term, num_offerings, parallel_with)
                           VALUES (?, ?, ?, ?, ?)""",
                        prepared,
                    )
                conn.execute("COMMIT")
            except Exception:
                try:
                    conn.execute("ROLLBACK")
                except Exception:
                    pass
                raise
        return len(prepared)

    def save_snapshot(self, name: str, payload: Any) -> dict:
        text = json.dumps(payload, ensure_ascii=False)
        with self._lock:
            conn = self._get_conn()
            with conn:
                cur = conn.execute(
                    "INSERT INTO schedule_snapshots(name, payload) VALUES (?, ?)",
                    (name, text),
                )
                return {"id": cur.lastrowid, "name": name}

    def list_snapshots(self) -> list[dict]:
        return self._rows(
            "SELECT id, name, created_at FROM schedule_snapshots ORDER BY id DESC"
        )

    def get_snapshot(self, snapshot_id: int) -> dict | None:
        row = self._row("SELECT * FROM schedule_snapshots WHERE id = ?", (snapshot_id,))
        if row is None:
            return None
        try:
            row["payload"] = json.loads(row["payload"])
        except Exception:
            row["payload"] = None
        return row

    def delete_snapshot(self, snapshot_id: int) -> bool:
        return self._tx("DELETE FROM schedule_snapshots WHERE id = ?", (snapshot_id,)) > 0

    def load_scheduling_context(self) -> dict:
        professors = self.list_professors()
        for p in professors:
            p["course_codes"] = [
                r["course_code"] for r in
                self._rows(
                    "SELECT course_code FROM professor_courses WHERE professor_code = ?",
                    (p["code"],),
                )
            ]
            p["free_intervals"] = self.get_professor_free_intervals(p["code"])

        rooms = self.list_rooms()
        for r in rooms:
            r["free_intervals"] = self.get_room_free_intervals(r["code"])

        return {
            "courses":        self.list_courses(),
            "professors":     professors,
            "rooms":          rooms,
            "room_types":     self.list_room_types(),
            "buildings":      self.list_buildings(),
            "faculties":      self.list_faculties(),
            "majors":         self.list_majors(),
            "course_setups":  self.list_course_setups(),
        }

    def health(self) -> dict:
        try:
            counts = {
                "majors":       self._scalar("SELECT COUNT(*) FROM majors") or 0,
                "courses":      self._scalar("SELECT COUNT(*) FROM courses") or 0,
                "professors":   self._scalar("SELECT COUNT(*) FROM professors") or 0,
                "faculties":    self._scalar("SELECT COUNT(*) FROM faculties") or 0,
                "buildings":    self._scalar("SELECT COUNT(*) FROM buildings") or 0,
                "rooms":        self._scalar("SELECT COUNT(*) FROM rooms") or 0,
                "room_types":   self._scalar("SELECT COUNT(*) FROM room_types") or 0,
                "course_setups": self._scalar("SELECT COUNT(*) FROM course_setups") or 0,
                "snapshots":    self._scalar("SELECT COUNT(*) FROM schedule_snapshots") or 0,
            }
            return {"ok": True, "path": self.db_path, "counts": counts}
        except Exception as e:
            return {"ok": False, "error": f"{type(e).__name__}: {e}"}

    def find_courses_without_professor(self) -> list[dict]:
        return self._rows(
            """SELECT c.* FROM courses c
               WHERE NOT EXISTS (
                   SELECT 1 FROM professor_courses pc WHERE pc.course_code = c.code
               )
               ORDER BY c.code"""
        )

    def find_courses_without_matching_room(self) -> list[dict]:
        return self._rows(
            """SELECT c.* FROM courses c
               WHERE c.room_type_code IS NOT NULL
                 AND NOT EXISTS (
                     SELECT 1 FROM rooms r WHERE r.room_type_code = c.room_type_code
                 )
               ORDER BY c.code"""
        )

    def find_professors_without_free_time(self) -> list[dict]:
        return self._rows(
            """SELECT p.* FROM professors p
               WHERE NOT EXISTS (
                   SELECT 1 FROM professor_free_times t WHERE t.professor_code = p.code
               )
               ORDER BY p.code"""
        )

    def find_rooms_without_free_time(self) -> list[dict]:
        return self._rows(
            """SELECT r.* FROM rooms r
               WHERE NOT EXISTS (
                   SELECT 1 FROM room_free_times t WHERE t.room_code = r.code
               )
               ORDER BY r.code"""
        )

    def _upsert_row(self, conn: sqlite3.Connection, table: str,
                    pk: dict, insert_fields: dict) -> bool:
        where = " AND ".join(f"{k} = ?" for k in pk)
        exists = conn.execute(
            f"SELECT 1 FROM {table} WHERE {where} LIMIT 1",
            tuple(pk.values()),
        ).fetchone()
        if exists:
            if insert_fields:
                sets = ", ".join(f"{k} = ?" for k in insert_fields)
                conn.execute(
                    f"UPDATE {table} SET {sets} WHERE {where}",
                    tuple(insert_fields.values()) + tuple(pk.values()),
                )
            return False
        cols = list(pk.keys()) + list(insert_fields.keys())
        vals = list(pk.values()) + list(insert_fields.values())
        placeholders = ", ".join("?" * len(cols))
        conn.execute(
            f"INSERT INTO {table} ({', '.join(cols)}) VALUES ({placeholders})",
            tuple(vals),
        )
        return True

    def _apply_upserts(self, table: str, pk_keys: list[str],
                       records: list[dict]) -> tuple[int, int]:
        imported = 0
        replaced = 0
        with self._lock:
            conn = self._get_conn()
            try:
                conn.execute("BEGIN")
                for row in records:
                    pk = {k: row[k] for k in pk_keys}
                    ins = {k: v for k, v in row.items() if k not in pk_keys}
                    if self._upsert_row(conn, table, pk, ins):
                        imported += 1
                    else:
                        replaced += 1
                conn.execute("COMMIT")
            except Exception:
                try:
                    conn.execute("ROLLBACK")
                except Exception:
                    pass
                raise
        return imported, replaced

    def export_majors_excel(self, path: str) -> dict:
        try:
            _require_openpyxl()
            rows = self.list_majors()
            _write_excel(path, MAJORS_HEADERS, rows, MAJORS_FIELDS)
            return {"ok": True, "path": path, "count": len(rows)}
        except Exception as e:
            return {"ok": False, "error": f"{type(e).__name__}: {e}"}

    def import_majors_excel(self, path: str) -> dict:
        try:
            _require_openpyxl()
            records = _read_excel(path, "majors")
            errors: list[dict] = []
            parsed: list[dict] = []
            for rec in records:
                row_idx = rec["_row"]
                try:
                    code = _req_str(rec, "code")
                    name = _req_str(rec, "name")
                    degree = _opt_str(rec, "degree", "")
                    term_count = _opt_int(rec, "term_count", 0, min_val=0)
                    faculty_code = _opt_str(rec, "faculty_code", "")
                    province = _opt_str(rec, "province", "")
                    parsed.append({
                        "code": code, "name": name, "degree": degree,
                        "term_count": term_count, "faculty_code": faculty_code,
                        "province": province,
                    })
                except _ImportErr as e:
                    errors.append({"row": row_idx, "column": e.column, "message": str(e)})
            if errors:
                return {"ok": False, "imported": 0, "replaced": 0, "errors": errors}
            imported, replaced = self._apply_upserts("majors", ["code"], parsed)
            return {"ok": True, "imported": imported, "replaced": replaced, "errors": []}
        except Exception as e:
            return {"ok": False, "imported": 0, "replaced": 0, "errors": [],
                    "error": f"{type(e).__name__}: {e}"}

    def export_courses_excel(
        self, path: str, major_code: str | None = None,
    ) -> dict:
        try:
            _require_openpyxl()
            rows = self.list_courses(major_code=major_code)
            _write_excel(path, COURSES_HEADERS, rows, COURSES_FIELDS)
            return {"ok": True, "path": path, "count": len(rows)}
        except Exception as e:
            return {"ok": False, "error": f"{type(e).__name__}: {e}"}

    def import_courses_excel(
        self, path: str, major_code: str | None = None,
    ) -> dict:
        try:
            _require_openpyxl()
            records, headers = _read_excel_with_headers(path, "courses")
            dros_format = (
                "course_basket" in headers
                or "prerequisites" in headers
                or "course_type" in headers
            )
            resolved_major = str(major_code or "").strip()
            if not resolved_major:
                resolved_major = Path(path).stem.strip()
            majors_set = {m["code"] for m in self.list_majors()}
            if resolved_major not in majors_set:
                return {
                    "ok": False, "imported": 0, "replaced": 0,
                    "errors": [{
                        "row": 0, "column": "major_code",
                        "message": (
                            f"رشته «{resolved_major}» وجود ندارد؛ "
                            "کد رشته از نام فایل خوانده می‌شود"
                        ),
                    }],
                }
            room_types_set = {r["code"] for r in self.list_room_types()}
            errors: list[dict] = []
            parsed: list[dict] = []
            seen: set[str] = set()
            for rec in records:
                row_idx = rec["_row"]
                try:
                    code = _req_str(rec, "code")
                    name = _req_str(rec, "name")
                    course_type = _opt_str(rec, "course_type", "")
                    theory_units = _opt_int(rec, "theory_units", 0, min_val=0)
                    practical_units = _opt_int(rec, "practical_units", 0, min_val=0)
                    theory_hours = _opt_int(rec, "theory_hours", 0, min_val=0)
                    practical_hours = _opt_int(rec, "practical_hours", 0, min_val=0)
                    prerequisites = _opt_str(rec, "prerequisites", "")
                    prerequisite_codes = _opt_str(rec, "prerequisite_codes", "")
                    min_term_passed = _opt_int(rec, "min_term_passed", 0, min_val=0)
                    min_units_passed = _opt_int(rec, "min_units_passed", 0, min_val=0)
                    course_basket = _opt_str(rec, "course_basket", "")
                    non_same_term_basket = _opt_str(rec, "non_same_term_basket", "")
                    suggested_term = _opt_int(rec, "suggested_term", 0, min_val=0)

                    if dros_format:
                        term = suggested_term if suggested_term >= 1 else 1
                        session_minutes = (theory_hours + practical_hours) * 60
                        if session_minutes <= 0:
                            session_minutes = (theory_units + practical_units) * 60
                        room_type_code = None
                        is_optional = 0
                    else:
                        term = _opt_int(rec, "term", 1, min_val=1)
                        session_minutes = _opt_int(rec, "session_minutes", 0, min_val=1)
                        if session_minutes % MINUTE_GRID != 0:
                            raise _ImportErr(
                                "session_minutes", f"باید مضرب {MINUTE_GRID} باشد"
                            )
                        room_type_code = _opt_str(rec, "room_type_code", "") or None
                        if room_type_code and room_type_code not in room_types_set:
                            raise _ImportErr(
                                "room_type_code",
                                f"نوع اتاق «{room_type_code}» وجود ندارد",
                            )
                        is_optional = _opt_bool01(rec, "is_optional", 0)

                    if session_minutes % MINUTE_GRID != 0:
                        raise _ImportErr(
                            "ساعت‌تئوری",
                            f"مدت جلسه باید مضرب {MINUTE_GRID} دقیقه باشد",
                        )
                    if code in seen:
                        raise _ImportErr("code", "کد درس تکراری در فایل")
                    seen.add(code)
                    parsed.append({
                        "major_code": resolved_major, "code": code, "name": name,
                        "theory_units": theory_units, "practical_units": practical_units,
                        "session_minutes": session_minutes, "term": term,
                        "course_type": course_type, "room_type_code": room_type_code,
                        "theory_hours": theory_hours, "practical_hours": practical_hours,
                        "is_optional": is_optional,
                        "prerequisites": prerequisites,
                        "prerequisite_codes": prerequisite_codes,
                        "min_term_passed": min_term_passed,
                        "min_units_passed": min_units_passed,
                        "course_basket": course_basket,
                        "non_same_term_basket": non_same_term_basket,
                        "suggested_term": suggested_term,
                    })
                except _ImportErr as e:
                    errors.append({"row": row_idx, "column": e.column, "message": str(e)})
            if errors:
                return {"ok": False, "imported": 0, "replaced": 0, "errors": errors}
            imported, replaced = self._apply_upserts(
                "courses", ["major_code", "code"], parsed
            )
            return {"ok": True, "imported": imported, "replaced": replaced, "errors": []}
        except Exception as e:
            return {"ok": False, "imported": 0, "replaced": 0, "errors": [],
                    "error": f"{type(e).__name__}: {e}"}

    def course_major_map(self) -> dict[str, str]:
        return {
            r["code"]: r["major_code"]
            for r in self._rows("SELECT code, major_code FROM courses")
        }

    def professor_export_rows(
        self, professor_codes: list[str] | None = None
    ) -> list[dict]:
        professors = self.list_professors()
        if professor_codes:
            wanted = {str(c).strip() for c in professor_codes}
            professors = [p for p in professors if p["code"] in wanted]
        course_names: dict[str, str] = {}
        for row in self._rows("SELECT code, name FROM courses"):
            course_names.setdefault(row["code"], row["name"])
        rows: list[dict] = []
        for p in professors:
            majors = self.list_professor_majors(p["code"])
            courses = [
                r["course_code"]
                for r in self.list_professor_courses(professor_code=p["code"])
            ]
            times = self.list_professor_free_times(p["code"])
            rows.append({
                **p,
                "major_codes_text": " ; ".join(majors),
                "course_codes_text": " ; ".join(
                    f"{code} - {course_names[code]}"
                    if course_names.get(code) else code
                    for code in courses
                ),
                "free_times_text": " ; ".join(
                    f"{DAYS_FA[t['day']]} {t['start']}-{t['end']}"
                    for t in times
                    if 0 <= t["day"] < len(DAYS_FA)
                ),
            })
        return rows

    def export_professors_excel(
        self, path: str, professor_codes: list[str] | None = None
    ) -> dict:
        try:
            _require_openpyxl()
            rows = self.professor_export_rows(professor_codes)
            _write_excel(
                path, PROFESSOR_EXPORT_HEADERS, rows, PROFESSOR_EXPORT_FIELDS
            )
            return {"ok": True, "path": path, "count": len(rows)}
        except Exception as e:
            return {"ok": False, "error": f"{type(e).__name__}: {e}"}

    def import_professors_excel(self, path: str) -> dict:
        try:
            _require_openpyxl()
            records = _read_excel(path, "professors")
            errors: list[dict] = []
            parsed: list[dict] = []
            for rec in records:
                row_idx = rec["_row"]
                try:
                    code = _req_str(rec, "code")
                    name = _req_str(rec, "name")
                    national_id = _opt_str(rec, "national_id", "")
                    phone = _opt_str(rec, "phone", "")
                    degree = _opt_str(rec, "degree", "")
                    collaboration_type = _opt_str(rec, "collaboration_type", "")
                    parsed.append({
                        "code": code, "name": name, "national_id": national_id,
                        "phone": phone, "degree": degree,
                        "collaboration_type": collaboration_type,
                    })
                except _ImportErr as e:
                    errors.append({"row": row_idx, "column": e.column, "message": str(e)})
            if errors:
                return {"ok": False, "imported": 0, "replaced": 0, "errors": errors}
            imported, replaced = self._apply_upserts("professors", ["code"], parsed)
            return {"ok": True, "imported": imported, "replaced": replaced, "errors": []}
        except Exception as e:
            return {"ok": False, "imported": 0, "replaced": 0, "errors": [],
                    "error": f"{type(e).__name__}: {e}"}

    def export_faculties_excel(self, path: str) -> dict:
        try:
            _require_openpyxl()
            rows = self.list_faculties()
            _write_excel(path, FACULTIES_HEADERS, rows, FACULTIES_FIELDS)
            return {"ok": True, "path": path, "count": len(rows)}
        except Exception as e:
            return {"ok": False, "error": f"{type(e).__name__}: {e}"}

    def import_faculties_excel(self, path: str) -> dict:
        try:
            _require_openpyxl()
            records = _read_excel(path, "faculties")
            errors: list[dict] = []
            parsed: list[dict] = []
            for rec in records:
                row_idx = rec["_row"]
                try:
                    code = _req_str(rec, "code")
                    name = _req_str(rec, "name")
                    location = _opt_str(rec, "location", "")
                    parsed.append({"code": code, "name": name, "location": location})
                except _ImportErr as e:
                    errors.append({"row": row_idx, "column": e.column, "message": str(e)})
            if errors:
                return {"ok": False, "imported": 0, "replaced": 0, "errors": errors}
            imported, replaced = self._apply_upserts("faculties", ["code"], parsed)
            return {"ok": True, "imported": imported, "replaced": replaced, "errors": []}
        except Exception as e:
            return {"ok": False, "imported": 0, "replaced": 0, "errors": [],
                    "error": f"{type(e).__name__}: {e}"}

    def export_buildings_excel(self, path: str) -> dict:
        try:
            _require_openpyxl()
            rows = self.list_buildings()
            _write_excel(path, BUILDINGS_HEADERS, rows, BUILDINGS_FIELDS)
            return {"ok": True, "path": path, "count": len(rows)}
        except Exception as e:
            return {"ok": False, "error": f"{type(e).__name__}: {e}"}

    def import_buildings_excel(self, path: str) -> dict:
        try:
            _require_openpyxl()
            records = _read_excel(path, "buildings")
            faculties_set = {f["code"] for f in self.list_faculties()}
            errors: list[dict] = []
            parsed: list[dict] = []
            for rec in records:
                row_idx = rec["_row"]
                try:
                    code = _req_str(rec, "code")
                    faculty_code = _req_str(rec, "faculty_code")
                    if faculty_code not in faculties_set:
                        raise _ImportErr("faculty_code", f"دانشکده «{faculty_code}» وجود ندارد")
                    name = _req_str(rec, "name")
                    parsed.append({
                        "code": code, "faculty_code": faculty_code, "name": name,
                    })
                except _ImportErr as e:
                    errors.append({"row": row_idx, "column": e.column, "message": str(e)})
            if errors:
                return {"ok": False, "imported": 0, "replaced": 0, "errors": errors}
            imported, replaced = self._apply_upserts("buildings", ["code"], parsed)
            return {"ok": True, "imported": imported, "replaced": replaced, "errors": []}
        except Exception as e:
            return {"ok": False, "imported": 0, "replaced": 0, "errors": [],
                    "error": f"{type(e).__name__}: {e}"}

    def export_rooms_excel(self, path: str) -> dict:
        try:
            _require_openpyxl()
            rows = self.list_rooms()
            _write_excel(path, ROOMS_HEADERS, rows, ROOMS_FIELDS)
            return {"ok": True, "path": path, "count": len(rows)}
        except Exception as e:
            return {"ok": False, "error": f"{type(e).__name__}: {e}"}

    def import_rooms_excel(self, path: str) -> dict:
        try:
            _require_openpyxl()
            records = _read_excel(path, "rooms")
            buildings_set = {b["code"] for b in self.list_buildings()}
            room_types_set = {r["code"] for r in self.list_room_types()}
            errors: list[dict] = []
            parsed: list[dict] = []
            for rec in records:
                row_idx = rec["_row"]
                try:
                    code = _req_str(rec, "code")
                    building_code = _req_str(rec, "building_code")
                    if building_code not in buildings_set:
                        raise _ImportErr("building_code",
                                         f"ساختمان «{building_code}» وجود ندارد")
                    room_type_code = _opt_str(rec, "room_type_code", "") or None
                    if room_type_code and room_type_code not in room_types_set:
                        raise _ImportErr("room_type_code",
                                         f"نوع اتاق «{room_type_code}» وجود ندارد")
                    parsed.append({
                        "code": code, "building_code": building_code,
                        "room_type_code": room_type_code,
                    })
                except _ImportErr as e:
                    errors.append({"row": row_idx, "column": e.column, "message": str(e)})
            if errors:
                return {"ok": False, "imported": 0, "replaced": 0, "errors": errors}
            imported, replaced = self._apply_upserts("rooms", ["code"], parsed)
            return {"ok": True, "imported": imported, "replaced": replaced, "errors": []}
        except Exception as e:
            return {"ok": False, "imported": 0, "replaced": 0, "errors": [],
                    "error": f"{type(e).__name__}: {e}"}

    def export_room_types_excel(self, path: str) -> dict:
        try:
            _require_openpyxl()
            rows = self.list_room_types()
            _write_excel(path, ROOM_TYPES_HEADERS, rows, ROOM_TYPES_FIELDS)
            return {"ok": True, "path": path, "count": len(rows)}
        except Exception as e:
            return {"ok": False, "error": f"{type(e).__name__}: {e}"}

    def import_room_types_excel(self, path: str) -> dict:
        try:
            _require_openpyxl()
            records = _read_excel(path, "room_types")
            errors: list[dict] = []
            parsed: list[dict] = []
            for rec in records:
                row_idx = rec["_row"]
                try:
                    code = _req_str(rec, "code")
                    name = _opt_str(rec, "name", "")
                    facilities = _opt_str(rec, "facilities", "")
                    parsed.append({"code": code, "name": name, "facilities": facilities})
                except _ImportErr as e:
                    errors.append({"row": row_idx, "column": e.column, "message": str(e)})
            if errors:
                return {"ok": False, "imported": 0, "replaced": 0, "errors": errors}
            imported, replaced = self._apply_upserts("room_types", ["code"], parsed)
            return {"ok": True, "imported": imported, "replaced": replaced, "errors": []}
        except Exception as e:
            return {"ok": False, "imported": 0, "replaced": 0, "errors": [],
                    "error": f"{type(e).__name__}: {e}"}

    def write_empty_template(self, kind: str, path: str) -> dict:
        try:
            _require_openpyxl()
            if kind not in _HEADER_TABLES:
                raise ValueError(f"نوع «{kind}» پشتیبانی نمی‌شود")
            headers, fields = _HEADER_TABLES[kind]
            _write_excel(path, headers, [], fields)
            return {"ok": True, "path": path, "kind": kind}
        except Exception as e:
            return {"ok": False, "error": f"{type(e).__name__}: {e}"}