import argparse
import logging
import os
import shutil
import sys
import time
import traceback
from pathlib import Path


LOGGER_NAME = "ClassScheduler"
_logger = logging.getLogger(LOGGER_NAME)

try:
    import webview
except ImportError as exc:
    webview = None
    _WEBVIEW_IMPORT_ERROR = exc
else:
    _WEBVIEW_IMPORT_ERROR = None

try:
    from CentralUnit.Api import API, get_initial_html
except ImportError as exc:
    API = None
    get_initial_html = None
    _APP_IMPORT_ERROR = exc
else:
    _APP_IMPORT_ERROR = None


APP_NAME = "University Class Scheduler"
DB_FILENAME = "scheduler.db"
DEFAULT_WIDTH = 1360
DEFAULT_HEIGHT = 880
DEFAULT_MIN_SIZE = (960, 640)
PROFILE_DIRNAME = ".webview-profile"
PROFILE_LOCK_NAME = "profile.lock"


def resolve_base_dir(cli_value):
    if cli_value:
        return Path(cli_value).expanduser().resolve()
    if getattr(sys, "frozen", False):
        return Path(sys.executable).resolve().parent
    return Path(sys.argv[0]).resolve().parent


def setup_logging(level: str, debug: bool) -> None:
    effective_level = logging.DEBUG if debug else getattr(logging, level)

    _logger.setLevel(effective_level)
    for handler in list(_logger.handlers):
        _logger.removeHandler(handler)
        try:
            handler.close()
        except Exception:
            pass
    _logger.propagate = False

    formatter = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    stream = logging.StreamHandler(stream=sys.stderr)
    stream.setLevel(logging.DEBUG if debug else logging.ERROR)
    stream.setFormatter(formatter)
    _logger.addHandler(stream)


def install_debug_file_handler(base_dir: Path) -> None:
    try:
        from logging.handlers import RotatingFileHandler

        base_dir.mkdir(parents=True, exist_ok=True)
        fh = RotatingFileHandler(
            filename=str(base_dir / "app.log"),
            maxBytes=2 * 1024 * 1024,
            backupCount=3,
            encoding="utf-8",
        )
        fh.setLevel(logging.DEBUG)
        fh.setFormatter(logging.Formatter(
            "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        ))
        _logger.addHandler(fh)
    except OSError:
        pass


def write_error(message: str, base_dir: Path, write_file: bool) -> None:
    _logger.error("%s", message)
    if not write_file:
        return
    error_path = base_dir / "error.txt"
    try:
        base_dir.mkdir(parents=True, exist_ok=True)
        error_path.write_text(message, encoding="utf-8")
        print(f"Error details written to: {error_path}", file=sys.stderr)
    except OSError as exc:
        print(f"Failed to write error file at {error_path}: {exc}", file=sys.stderr)


def parse_args(argv):
    parser = argparse.ArgumentParser(prog="ClassScheduler", add_help=True)
    parser.add_argument(
        "--debug", action="store_true",
        help="webview debug + full logging to stderr and app.log",
    )
    parser.add_argument(
        "--base-dir", type=str, default=None,
        help="Directory for scheduler.db, error.txt and (debug) app.log",
    )
    parser.add_argument(
        "--log-level",
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
        default="ERROR",
        help="stderr verbosity (default ERROR - silent unless something goes wrong)",
    )
    parser.add_argument(
        "--no-error-log", action="store_true",
        help="Do not write error.txt on crash",
    )
    parser.add_argument(
        "--theme",
        choices=["dark", "light"],
        default="light",
        help="Initial UI theme (default: light)",
    )
    known, _ = parser.parse_known_args(argv)
    return known


def log_webview_version():
    try:
        from importlib.metadata import PackageNotFoundError, version
        try:
            ver = version("pywebview")
            _logger.debug("pywebview version: %s", ver)
        except PackageNotFoundError:
            _logger.debug("pywebview version metadata not found.")
    except Exception:
        pass


def _lock_profile_handle(handle) -> bool:
    try:
        if os.name == "nt":
            import msvcrt
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except OSError:
        return False


def _unlock_profile_handle(handle) -> None:
    try:
        if os.name == "nt":
            import msvcrt
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            import fcntl
            fcntl.flock(handle.fileno(), fcntl.LOCK_UN)
    except OSError:
        pass


def _open_profile_lock(profile_dir: Path):
    lock_path = profile_dir / PROFILE_LOCK_NAME
    handle = open(lock_path, "a+b")
    try:
        handle.seek(0)
        if handle.read(1) == b"":
            handle.seek(0)
            handle.write(b"0")
            handle.flush()
        handle.seek(0)
    except OSError:
        pass
    if _lock_profile_handle(handle):
        return handle
    try:
        handle.close()
    except OSError:
        pass
    return None


def release_stale_webview_profiles(root: Path) -> None:
    try:
        entries = list(root.iterdir())
    except OSError:
        return
    for entry in entries:
        if not entry.is_dir():
            continue
        handle = _open_profile_lock(entry)
        if handle is None:
            continue
        try:
            _unlock_profile_handle(handle)
            handle.close()
            shutil.rmtree(entry, ignore_errors=True)
        except OSError:
            _logger.debug("stale profile cleanup failed: %s", entry, exc_info=True)


def create_webview_profile(base_dir: Path):
    root = base_dir / PROFILE_DIRNAME
    root.mkdir(parents=True, exist_ok=True)
    release_stale_webview_profiles(root)
    profile_dir = root / f"session-{os.getpid()}-{int(time.time() * 1000)}"
    profile_dir.mkdir(parents=True, exist_ok=True)
    handle = _open_profile_lock(profile_dir)
    return str(profile_dir), handle


def initialize_database(base_dir: Path):
    try:
        from CentralUnit.DBConfigure import DBManager
    except ImportError as exc:
        _logger.debug("DBConfigure not available: %s", exc)
        return None

    db_path = base_dir / DB_FILENAME
    try:
        db = DBManager(str(db_path))
        init = (
            getattr(db, "init_schema", None)
            or getattr(db, "ensure_schema", None)
            or getattr(db, "initialize", None)
        )
        if callable(init):
            report = init()
            _logger.debug("schema report: %s", report)
        if not callable(getattr(db, "excel_supported", None)):
            _logger.warning(
                "DBManager has no excel_supported() method - Excel import/export may be unavailable"
            )
        _logger.debug("Database ready at %s", db_path)
        return db
    except Exception:
        _logger.error("Database initialization failed:\n%s", traceback.format_exc())
        return None


def register_commands(api, db) -> None:
    try:
        from ScheduleEngin.Scheduler import register_commands as reg
    except ImportError:
        _logger.debug("Scheduler module not available yet.")
        return
    except Exception:
        _logger.error("Scheduler import failed:\n%s", traceback.format_exc())
        return

    try:
        reg(api, db)
        _logger.debug("Scheduler commands registered.")
    except Exception:
        _logger.error("Scheduler registration failed:\n%s", traceback.format_exc())


def _excel_supported() -> bool:
    try:
        from CentralUnit import DBConfigure
        fn = getattr(DBConfigure, "excel_supported", None)
        if callable(fn):
            return bool(fn())
    except Exception:
        pass
    return False


def run_app(args, base_dir: Path):
    if webview is None:
        raise RuntimeError(
            f"pywebview is required but not installed: {_WEBVIEW_IMPORT_ERROR}"
        )
    if API is None or get_initial_html is None:
        raise RuntimeError(
            f"Application modules could not be imported: {_APP_IMPORT_ERROR}. "
            "Ensure CentralUnit/Api.py and the UI/ page modules are present alongside Program.py."
        )

    log_webview_version()
    _logger.debug("base_dir=%s db=%s", base_dir, base_dir / DB_FILENAME)

    db = initialize_database(base_dir)

    if not _excel_supported():
        print(
            "openpyxl not installed - Excel import/export commands will be unavailable",
            file=sys.stderr,
        )

    # The app no longer persists a browser profile on disk; pywebview keeps
    # any browser state in a temporary directory instead.
    profile_handle = None

    api = None
    try:
        initial_html = get_initial_html(args.theme)
        api = API(window=None)

        try:
            api.base_dir = str(base_dir)
            api.db_path = str(base_dir / DB_FILENAME)
            api.db = db
        except Exception:
            _logger.debug("api attribute setup failed", exc_info=True)

        window = webview.create_window(
            title=APP_NAME,
            html=initial_html,
            js_api=api,
            width=DEFAULT_WIDTH,
            height=DEFAULT_HEIGHT,
            resizable=True,
            min_size=DEFAULT_MIN_SIZE,
            confirm_close=True,
        )
        api._window = window

        def _on_window_closed():
            try:
                api._window = None
            except Exception:
                _logger.debug("window closed handler failed", exc_info=True)

        events = getattr(window, "events", None)
        closed_event = getattr(events, "closed", None) if events is not None else None
        if closed_event is not None:
            try:
                closed_event += _on_window_closed
            except Exception:
                _logger.debug("closed event registration failed", exc_info=True)

        register_commands(api, db)

        webview.start(
            debug=args.debug,
            private_mode=True,
        )
        _logger.debug("Program terminated normally.")
    finally:
        if api is not None:
            try:
                api.shutdown()
            except Exception:
                _logger.debug("api shutdown failed", exc_info=True)
        if profile_handle is not None:
            _unlock_profile_handle(profile_handle)
            try:
                profile_handle.close()
            except OSError:
                _logger.debug("profile lock close failed", exc_info=True)
        try:
            if db is not None:
                close = getattr(db, "close", None)
                if callable(close):
                    close()
        except Exception:
            _logger.debug("database close failed", exc_info=True)


def main(argv=None):
    args = parse_args(sys.argv[1:] if argv is None else argv)
    base_dir = resolve_base_dir(args.base_dir)
    setup_logging(args.log_level, args.debug)
    if args.debug:
        install_debug_file_handler(base_dir)

    try:
        run_app(args, base_dir)
    except SystemExit:
        raise
    except KeyboardInterrupt:
        _logger.info("Interrupted by user.")
        return 130
    except Exception:
        write_error(
            traceback.format_exc(),
            base_dir,
            write_file=not args.no_error_log,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
