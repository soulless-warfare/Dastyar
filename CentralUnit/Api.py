from __future__ import annotations

import json
import logging
import threading
from typing import Any, Callable

from UI.LoginUI import LOGIN
from UI.MainUI import MAIN
from UI.UsersUI import USERS
from UI.MajorsUI import MAJORS
from UI.CoursesUI import COURSES
from UI.ProfessorsUI import PROFESSORS
from UI.FacultiesUI import FACULTIES
from UI.BuildingsUI import BUILDINGS
from UI.RoomsUI import ROOMS
from UI.RoomTypesUI import ROOM_TYPES
from UI.PlanningUI import PLANNING
from UI.ScheduleResultUI import SCHEDULE_RESULT

_logger = logging.getLogger(__name__)

_PAGE_LOAD_DELAY = 0.15

DARK_THEME = {
    "__COLOR_BG_0__":            "#070C09",
    "__COLOR_BG_PANEL__":        "#0F1713",
    "__COLOR_BG_INPUT__":        "#0A110D",
    "__COLOR_BG_CONSOLE__":      "#050806",
    "__COLOR_BG_OVERLAY__":      "#16221C",
    "__COLOR_BG_DEEP__":         "#030504",
    "__COLOR_BG_HERO__":         "#0F1713",
    "__COLOR_BG_CARD_BOTTOM__":  "#0F1713",
    "__COLOR_CANVAS_BG__":       "#070C09",
    "__COLOR_SURFACE_BASE__":    "#0F1713",
    "__COLOR_BORDER_BASE__":     "#1A2A22",
    "__COLOR_BORDER_2_BASE__":   "#253B30",
    "__COLOR_BORDER_HI_BASE__":  "#00E676",
    "__COLOR_TEXT__":            "#F0FDF4",
    "__COLOR_TEXT_2__":          "#86EFAC",
    "__COLOR_TEXT_3__":          "#4ADE80",
    "__COLOR_ACCENT__":          "#00E676",
    "__COLOR_ACCENT_2__":        "#34D399",
    "__COLOR_ACCENT_3__":        "#10B981",
    "__COLOR_ACCENT_4__":        "#06B6D4",
    "__COLOR_ACCENT_5__":        "#059669",
    "__COLOR_ACCENT_HOVER__":    "#00C853",
    "__COLOR_WARN__":            "#FBBF24",
    "__COLOR_DANGER__":          "#F43F5E",
    "__COLOR_WHITE__":           "#FFFFFF",
    "__COLOR_BLACK__":           "#000000",
    "__COLOR_NEAR_BLACK__":      "#070C09",
    "__COLOR_ON_SUCCESS__":      "#022C22",
    "__COLOR_AMBER__":           "#F59E0B",
    "__COLOR_AMBER_300__":       "#FCD34D",
    "__COLOR_AMBER_800__":       "#92400E",
    "__COLOR_AMBER_900__":       "#78350F",
    "__COLOR_AMBER_DARK__":      "#D97706",
    "__COLOR_RED_100__":         "#4C0519",
    "__COLOR_RED_200__":         "#881337",
    "__COLOR_RED_300__":         "#FDA4AF",
    "__COLOR_RED_700__":         "#BE123C",
    "__COLOR_GREEN_300__":       "#6EE7B7",
    "__COLOR_VIOLET_300__":      "#C4B5FD",
    "__COLOR_BLUE_300__":        "#93C5FD",
    "__COLOR_INDIGO_300__":      "#A5B4FC",
    "__COLOR_PURPLE_300__":      "#D8B4FE",
    "__COLOR_CYAN_300__":        "#67E8F9",
    "__COLOR_TEAL_300__":        "#5EEAD4",
    "__COLOR_EMERALD_300__":     "#6EE7B7",
    "__COLOR_PINK_300__":        "#F9A8D4",
    "__COLOR_PINK_400__":        "#F472B6",
    "__COLOR_PINK_100__":        "#831843",
    "__COLOR_ROSE_400__":        "#FB7185",
    "__COLOR_YELLOW_200__":      "#FEF08A",
    "__COLOR_FUCHSIA_300__":     "#F0ABFC",
    "__COLOR_ORANGE_300__":      "#FDBA74",
    "__COLOR_HTML__":            "#FB923C",
    "__COLOR_SLATE_300__":       "#CBD5E1",
    "__COLOR_SLATE_400__":       "#94A3B8",
    "__COLOR_SLATE_BASE__":      "#64748B",
    "__COLOR_WIRE_DEFAULT__":    "#00E676",
    "__COLOR_CHESS_LIGHT__":     "#E2E8F0",
    "__COLOR_CHESS_DARK__":      "#1A2A22",
    "__COLOR_INPUT_BG__":        "#0A110D",
    "__COLOR_INPUT_FG__":        "#00E676",
    "__COLOR_TOPO_INPUT_BG__":   "#064E3B",
    "__COLOR_TERM_BG__":         "#070C09",
    "__COLOR_TERM_FG__":         "#E2E8F0",
    "__COLOR_TERM_TABS_BG__":    "#0F1713",
    "__COLOR_SIDEBAR_BG__":      "#070C09",
    "__COLOR_SIDEBAR_HOVER__":   "#16221C",
    "__COLOR_SIDEBAR_ACTIVE__":  "#00E676",
    "__COLOR_SIDEBAR_TEXT__":    "#64748B",
    "__COLOR_SIDEBAR_TEXT_ACTIVE__": "#022C22",
    "__COLOR_SIDEBAR_BORDER__":  "#1A2A22",
    "__COLOR_GLASS_BG__":        "rgba(15, 23, 19, 0.7)",
    "__COLOR_GLASS_BORDER__":    "rgba(0, 230, 118, 0.1)",
    "__COLOR_SHADOW__":          "0 8px 32px rgba(0, 0, 0, 0.6)",
    "__COLOR_BG_MESH_1__":       "radial-gradient(circle at 10% 20%, rgba(0, 230, 118, 0.08), transparent 40%)",
    "__COLOR_BG_MESH_2__":       "radial-gradient(circle at 90% 80%, rgba(6, 182, 212, 0.05), transparent 40%)"
}

LIGHT_THEME = {
    "__COLOR_BG_0__":            "#F4F7F6",
    "__COLOR_BG_PANEL__":        "#FFFFFF",
    "__COLOR_BG_INPUT__":        "#FFFFFF",
    "__COLOR_BG_CONSOLE__":      "#F0F4F2",
    "__COLOR_BG_OVERLAY__":      "#E8EFEA",
    "__COLOR_BG_DEEP__":         "#DFE7E2",
    "__COLOR_BG_HERO__":         "#E8EFEA",
    "__COLOR_BG_CARD_BOTTOM__":  "#FFFFFF",
    "__COLOR_CANVAS_BG__":       "#F4F7F6",
    "__COLOR_SURFACE_BASE__":    "#FFFFFF",
    "__COLOR_BORDER_BASE__":     "#D1DCD6",
    "__COLOR_BORDER_2_BASE__":   "#B9C9C0",
    "__COLOR_BORDER_HI_BASE__":  "#064E3B",
    "__COLOR_TEXT__":            "#0F172A",
    "__COLOR_TEXT_2__":          "#475569",
    "__COLOR_TEXT_3__":          "#94A3B8",
    "__COLOR_ACCENT__":          "#064E3B",
    "__COLOR_ACCENT_2__":        "#059669",
    "__COLOR_ACCENT_3__":        "#10B981",
    "__COLOR_ACCENT_4__":        "#0891B2",
    "__COLOR_ACCENT_5__":        "#047857",
    "__COLOR_ACCENT_HOVER__":    "#022C22",
    "__COLOR_WARN__":            "#D97706",
    "__COLOR_DANGER__":          "#E11D48",
    "__COLOR_WHITE__":           "#FFFFFF",
    "__COLOR_BLACK__":           "#000000",
    "__COLOR_NEAR_BLACK__":      "#F4F7F6",
    "__COLOR_ON_SUCCESS__":      "#FFFFFF",
    "__COLOR_AMBER__":           "#B45309",
    "__COLOR_AMBER_300__":       "#92400E",
    "__COLOR_AMBER_800__":       "#78350F",
    "__COLOR_AMBER_900__":       "#451A03",
    "__COLOR_AMBER_DARK__":      "#92400E",
    "__COLOR_RED_100__":         "#FFE4E6",
    "__COLOR_RED_200__":         "#FECDD3",
    "__COLOR_RED_300__":         "#BE123C",
    "__COLOR_RED_700__":         "#881337",
    "__COLOR_GREEN_300__":       "#047857",
    "__COLOR_VIOLET_300__":      "#6D28D9",
    "__COLOR_BLUE_300__":        "#1D4ED8",
    "__COLOR_INDIGO_300__":      "#4338CA",
    "__COLOR_PURPLE_300__":      "#7E22CE",
    "__COLOR_CYAN_300__":        "#0E7490",
    "__COLOR_TEAL_300__":        "#0F766E",
    "__COLOR_EMERALD_300__":     "#047857",
    "__COLOR_PINK_300__":        "#BE185D",
    "__COLOR_PINK_400__":        "#DB2777",
    "__COLOR_PINK_100__":        "#FCE7F3",
    "__COLOR_ROSE_400__":        "#E11D48",
    "__COLOR_YELLOW_200__":      "#A16207",
    "__COLOR_FUCHSIA_300__":     "#A21CAF",
    "__COLOR_ORANGE_300__":      "#C2410C",
    "__COLOR_HTML__":            "#EA580C",
    "__COLOR_SLATE_300__":       "#475569",
    "__COLOR_SLATE_400__":       "#64748B",
    "__COLOR_SLATE_BASE__":      "#94A3B8",
    "__COLOR_WIRE_DEFAULT__":    "#064E3B",
    "__COLOR_CHESS_LIGHT__":     "#F4F7F6",
    "__COLOR_CHESS_DARK__":      "#CBD5E1",
    "__COLOR_INPUT_BG__":        "#F4F7F6",
    "__COLOR_INPUT_FG__":        "#15803D",
    "__COLOR_TOPO_INPUT_BG__":   "#DCFCE7",
    "__COLOR_TERM_BG__":         "#FFFFFF",
    "__COLOR_TERM_FG__":         "#0F172A",
    "__COLOR_TERM_TABS_BG__":    "#F0F4F2",
    "__COLOR_SIDEBAR_BG__":      "#FFFFFF",
    "__COLOR_SIDEBAR_HOVER__":   "#E8EFEA",
    "__COLOR_SIDEBAR_ACTIVE__":  "#064E3B",
    "__COLOR_SIDEBAR_TEXT__":    "#64748B",
    "__COLOR_SIDEBAR_TEXT_ACTIVE__": "#FFFFFF",
    "__COLOR_SIDEBAR_BORDER__":  "#D1DCD6",
    "__COLOR_GLASS_BG__":        "rgba(255, 255, 255, 0.85)",
    "__COLOR_GLASS_BORDER__":    "rgba(6, 78, 59, 0.08)",
    "__COLOR_SHADOW__":          "0 4px 20px rgba(0, 0, 0, 0.05)",
    "__COLOR_BG_MESH_1__":       "radial-gradient(circle at 10% 20%, rgba(6, 78, 59, 0.03), transparent 30%)",
    "__COLOR_BG_MESH_2__":       "radial-gradient(circle at 90% 80%, rgba(8, 145, 178, 0.03), transparent 30%)"
}


THEME = LIGHT_THEME

PAGE_REGISTRY: dict[str, str] = {
    "Login":      LOGIN,
    "Main":       MAIN,
    "Users":      USERS,
    "Majors":     MAJORS,
    "Courses":    COURSES,
    "Professors": PROFESSORS,
    "Faculties":  FACULTIES,
    "Buildings":  BUILDINGS,
    "Rooms":      ROOMS,
    "RoomTypes":  ROOM_TYPES,
    "Planning":   PLANNING,
    "Schedule":   SCHEDULE_RESULT,
}

DEFAULT_PAGE = "Main"


def themed_html(html: str, theme: dict | None = None) -> str:
    if theme is None:
        theme = THEME
    for placeholder, value in theme.items():
        if placeholder in html:
            html = html.replace(placeholder, value)
    return html


def get_initial_html(theme: str | dict = "light") -> str:
    if isinstance(theme, str):
        palette = LIGHT_THEME if theme.lower() == "light" else DARK_THEME
    elif isinstance(theme, dict):
        palette = theme
    else:
        palette = DARK_THEME
    return themed_html(LOGIN, palette)


class API:
    def __init__(self, window=None):
        self._window = window
        self._dispatch: dict[str, Callable[[dict], Any]] = {}
        self._now_page: str = DEFAULT_PAGE
        self._page_load_timer: threading.Timer | None = None
        self._page_load_lock = threading.Lock()
        self._shutdown_hooks: list[Callable[[], Any]] = []

        self.current_user: dict | None = None
        self.permission_guard: Callable[[str, dict], Any] | None = None

        self._page_templates: dict[str, str] = dict(PAGE_REGISTRY)
        self._pages: dict[str, str] = dict(PAGE_REGISTRY)

        self._current_theme: dict = THEME
        self._is_dark: bool = False

        self._apply_theme_to_pages(THEME)

    def register_command(self, name: str, handler: Callable[[dict], Any]) -> None:
        self._dispatch[name] = handler
        _logger.info("registered command: %s", name)

    def unregister_command(self, name: str) -> None:
        self._dispatch.pop(name, None)

    def add_shutdown_hook(self, handler: Callable[[], Any]) -> None:
        if callable(handler) and handler not in self._shutdown_hooks:
            self._shutdown_hooks.append(handler)

    def shutdown(self) -> None:
        with self._page_load_lock:
            self._cancel_pending_page_load()
        for handler in list(self._shutdown_hooks):
            try:
                handler()
            except Exception:
                _logger.debug("shutdown hook failed", exc_info=True)
        self._shutdown_hooks = []
        self._window = None

    def list_commands(self) -> dict:
        return {"ok": True, "commands": sorted(self._dispatch.keys())}

    def run_command(self, name: str, payload: dict | None = None) -> dict:
        try:
            guard = self.permission_guard
            if guard is not None:
                denied = guard(name, payload or {})
                if denied:
                    return denied
            handler = self._dispatch.get(name)
            if handler is None:
                return {"ok": False, "error": f"command not found: {name}"}
            result = handler(payload or {})
            if isinstance(result, dict):
                result.setdefault("ok", True)
                return result
            return {"ok": True, "result": result}
        except Exception as e:
            import traceback
            traceback.print_exc()
            _logger.exception("run_command(%s) failed", name)
            return {"ok": False, "error": f"{type(e).__name__}: {e}"}

    def _apply_theme_to_pages(self, theme: dict) -> int:
        total = 0
        for page_name, template in self._page_templates.items():
            html = template
            for placeholder, color in theme.items():
                if placeholder in html:
                    html = html.replace(placeholder, color)
                    total += 1
            self._pages[page_name] = html
        self._current_theme = theme
        self._is_dark = (theme is DARK_THEME)
        return total

    def apply_theme(self, theme: dict | None = None, reload: bool = True) -> dict:
        if theme is None:
            theme = THEME
        if not isinstance(theme, dict):
            return {"ok": False, "error": "theme must be a dict"}
        if not self._page_templates:
            return {"ok": False, "error": "page templates not initialized"}
        try:
            total = self._apply_theme_to_pages(theme)
            _logger.info(
                "apply_theme: %d pages, %d replacements",
                len(self._page_templates), total,
            )
            if reload and self._window is not None and self._now_page:
                try:
                    self.load_page(self._now_page)
                except Exception as e:
                    _logger.debug("reload after theme failed: %s", e)
            return {
                "ok": True,
                "pages": len(self._page_templates),
                "replacements": total,
                "name": self.get_current_theme_name(),
            }
        except Exception as e:
            _logger.exception("apply_theme failed")
            return {"ok": False, "error": f"{type(e).__name__}: {e}"}

    def apply_dark_theme(self) -> dict:
        return self.apply_theme(DARK_THEME)

    def apply_light_theme(self) -> dict:
        return self.apply_theme(LIGHT_THEME)

    def reset_theme(self) -> dict:
        return self.apply_theme(THEME)

    def get_current_theme_name(self) -> str:
        return "dark" if self._is_dark else "light"

    def toggle_theme(self) -> dict:
        if self._is_dark:
            return self.apply_light_theme()
        return self.apply_dark_theme()

    def get_current_theme(self) -> dict:
        return dict(self._current_theme) if isinstance(self._current_theme, dict) else {}

    def is_dark_theme(self) -> bool:
        return self._is_dark

    def validate_templates(self) -> dict:
        total_ph = 0
        per_page: dict[str, int] = {}
        for page_name, template in self._page_templates.items():
            found = sum(1 for ph in THEME.keys() if ph in template)
            per_page[page_name] = found
            total_ph += found
        if total_ph == 0:
            hint = (
                "فایل‌های UI.py جایگزینی را از قبل انجام داده‌اند. "
                "برای فعال‌سازی theme-switching، جایگزینی رنگ‌ها را از "
                "فایل‌های UI.py حذف کنید و بگذارید apply_theme این کار را انجام دهد."
            )
        else:
            hint = "آماده است — theme-switching کار می‌کند."
        return {
            "ok": True,
            "count": total_ph,
            "per_page": per_page,
            "has_placeholders": total_ph > 0,
            "hint": hint,
        }

    def _cancel_pending_page_load(self):
        timer = self._page_load_timer
        if timer is not None:
            try:
                timer.cancel()
            except Exception:
                pass
            self._page_load_timer = None

    def load_page(self, page_name: str) -> bool:
        if page_name != "Login" and not self.current_user:
            page_name = "Login"
        html = self._pages.get(page_name)
        if not html:
            _logger.warning("Unknown page requested: %s (available: %s)",
                            page_name, list(self._pages.keys()))
            return False
        self._now_page = page_name
        win = self._window
        if win is None:
            return True
        with self._page_load_lock:
            self._cancel_pending_page_load()

            def _deferred_load():
                try:
                    local_win = self._window
                    if local_win is None:
                        return
                    local_win.load_html(html)
                except Exception as e:
                    _logger.debug("load_html failed: %s", e)

            timer = threading.Timer(_PAGE_LOAD_DELAY, _deferred_load)
            timer.daemon = True
            self._page_load_timer = timer
            timer.start()
        return True

    def navigate(self, page_name: str) -> bool:
        return self.load_page(page_name)

    def current_page(self) -> dict:
        return {"ok": True, "page": self._now_page, "available": list(self._pages.keys())}

    def _resolve_window(self):
        win = self._window
        if win is not None:
            return win
        try:
            import webview
            if webview.windows:
                return webview.windows[0]
        except Exception:
            pass
        return None

    def maximize_window(self) -> bool:
        try:
            win = self._resolve_window()
            if win is not None:
                try:
                    win.maximize()
                except AttributeError:
                    pass
                return True
        except Exception as e:
            _logger.debug("maximize_window failed: %s", e)
        return False

    @staticmethod
    def _dialog_type(name: str, fallback: int) -> int:
        try:
            import webview as _wv
            if hasattr(_wv, "FileDialog"):
                return getattr(_wv.FileDialog, name)
            return getattr(_wv, name, fallback)
        except Exception:
            return fallback

    def _ask_save_path(self, filename: str, file_types=None):
        win = self._resolve_window()
        if win is None:
            return None
        try:
            dialog_type = self._dialog_type("SAVE", 2)
            result = win.create_file_dialog(dialog_type, save_filename=filename)
            if not result:
                return None
            return result if isinstance(result, str) else result[0]
        except Exception as e:
            _logger.debug("save dialog failed: %s", e)
            return None

    def _ask_open_path(self, file_types=("JSON files (*.json)", "All files (*.*)")):
        win = self._resolve_window()
        if win is None:
            return None
        try:
            dialog_type = self._dialog_type("OPEN", 1)
            try:
                result = win.create_file_dialog(
                    dialog_type, allow_multiple=False, file_types=file_types,
                )
            except TypeError:
                result = win.create_file_dialog(dialog_type, allow_multiple=False)
            if not result:
                return None
            return result if isinstance(result, str) else result[0]
        except Exception as e:
            _logger.debug("open dialog failed: %s", e)
            return None

    def export_json(self, content, filename: str = "schedule.json") -> dict:
        try:
            if isinstance(content, (dict, list)):
                text = json.dumps(content, ensure_ascii=False, indent=2)
            else:
                text = str(content or "")
            path = self._ask_save_path(filename)
            if not path:
                return {"ok": False, "error": "cancelled"}
            if not path.lower().endswith(".json"):
                path += ".json"
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            return {"ok": True, "path": path}
        except Exception as e:
            _logger.debug("export_json failed: %s", e)
            return {"ok": False, "error": f"{type(e).__name__}: {e}"}

    def import_json(self) -> dict:
        try:
            path = self._ask_open_path()
            if not path:
                return {"ok": False, "error": "cancelled"}
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            return {"ok": True, "data": json.loads(content), "path": path}
        except Exception as e:
            _logger.debug("import_json failed: %s", e)
            return {"ok": False, "error": f"{type(e).__name__}: {e}"}

    def export_excel(self, kind: str, content_bytes: bytes, default_filename: str) -> dict:
        try:
            path = self._ask_save_path(default_filename or f"{kind}.xlsx")
            if not path:
                return {"ok": False, "error": "cancelled"}
            if not path.lower().endswith(".xlsx"):
                path += ".xlsx"
            with open(path, "wb") as f:
                f.write(content_bytes)
            return {"ok": True, "path": path}
        except Exception as e:
            _logger.debug("export_excel failed: %s", e)
            return {"ok": False, "error": f"{type(e).__name__}: {e}"}

    def import_excel(self) -> dict:
        try:
            path = self._ask_open_path([("Excel files (*.xlsx)", "*.xlsx")])
            if not path:
                return {"ok": False, "error": "cancelled"}
            return {"ok": True, "path": path}
        except Exception as e:
            _logger.debug("import_excel failed: %s", e)
            return {"ok": False, "error": f"{type(e).__name__}: {e}"}