"""Colours, fonts, icons and window setup - the look of the whole program.

Owner: Member 2

Change a colour here and every screen follows.
"""

import ctypes
import sys
import tkinter as tk
import tkinter.font as tkfont
from tkinter import ttk

# ---------- colours ----------
BG = "#0d0f14"          # window background
SIDEBAR = "#11141b"
SURFACE = "#161922"     # cards
SURFACE_2 = "#1d212c"   # inputs, hover
SURFACE_3 = "#262b38"   # stronger hover
BORDER = "#262a36"
BORDER_STRONG = "#353b4b"

TEXT = "#e9ebf1"
MUTED = "#8b93a7"
FAINT = "#5b6377"

ACCENT = "#6366f1"
ACCENT_HOVER = "#7a7df5"
ACCENT_TEXT = "#a5b4fc"
ACCENT_DIM = "#1f2347"

SUCCESS = "#34d399"
SUCCESS_DIM = "#10291f"
DANGER = "#f87171"
DANGER_DIM = "#2f1618"
DANGER_HOVER = "#41191c"
WARNING = "#fbbf24"
WARNING_DIM = "#2e2410"

# ---------- fonts and icons (filled in by setup) ----------
FAMILY = "Segoe UI"
FAMILY_SEMIBOLD = "Segoe UI Semibold"
ICON_FAMILY = "Segoe MDL2 Assets"
HAS_ICON_FONT = True

# Glyphs from the Windows "Segoe MDL2 Assets" font, with plain fallbacks
# for computers that do not have it.
ICONS = {
    "cap": ("", "◆"), "list": ("", "≡"), "history": ("", "↺"),
    "report": ("", "▤"), "book": ("", "▣"), "users": ("", "☺"),
    "logout": ("", "⏻"), "clock": ("", "◷"), "check": ("", "✓"),
    "close": ("", "✕"), "add": ("", "+"), "delete": ("", "✕"),
    "search": ("", "⌕"), "save": ("", "✓"), "download": ("", "↓"),
    "left": ("", "‹"), "right": ("", "›"), "info": ("", "i"),
    "warning": ("", "!"), "lock": ("", "■"), "edit": ("", "✎"),
    "back": ("", "←"), "ok_circle": ("", "✓"), "error_circle": ("", "!"),
    "trend": ("", "↗"), "flag": ("", "⚑"),
}

SCALE = 1.0


def icon(name):
    glyph, fallback = ICONS[name]
    return glyph if HAS_ICON_FONT else fallback


def px(value):
    """Scale a pixel size for high-DPI screens so the layout keeps its proportions."""
    return int(round(value * SCALE))


def font(size, weight="normal"):
    """weight is 'normal', 'semibold' or 'bold'."""
    if weight == "semibold":
        return (FAMILY_SEMIBOLD, size)
    return (FAMILY, size, weight)


def icon_font(size):
    return (ICON_FAMILY, size)


def enable_dpi_awareness():
    """Ask Windows for sharp (not blurry, stretched) text. Call before tk.Tk()."""
    if sys.platform == "win32":
        try:
            ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except (AttributeError, OSError):
            pass


def dark_title_bar(window):
    """Make the Windows 10/11 title bar dark to match the app."""
    if sys.platform != "win32":
        return
    try:
        window.update_idletasks()
        hwnd = ctypes.windll.user32.GetParent(window.winfo_id())
        value = ctypes.c_int(1)
        ctypes.windll.dwmapi.DwmSetWindowAttribute(hwnd, 20, ctypes.byref(value), ctypes.sizeof(value))
    except (AttributeError, OSError):
        pass


def setup(root):
    """Prepare fonts, scaling and ttk widget styles. Call once at start-up."""
    global SCALE, FAMILY, FAMILY_SEMIBOLD, HAS_ICON_FONT

    SCALE = max(1.0, root.winfo_fpixels("1i") / 96)

    families = set(tkfont.families(root))
    if "Segoe UI" not in families:
        FAMILY = "Helvetica"
    if "Segoe UI Semibold" not in families:
        FAMILY_SEMIBOLD = FAMILY
    HAS_ICON_FONT = ICON_FAMILY in families

    root.configure(bg=BG)
    root.option_add("*Font", font(10))
    root.option_add("*TCombobox*Listbox.background", SURFACE_2)
    root.option_add("*TCombobox*Listbox.foreground", TEXT)
    root.option_add("*TCombobox*Listbox.selectBackground", ACCENT)
    root.option_add("*TCombobox*Listbox.selectForeground", "#ffffff")
    root.option_add("*TCombobox*Listbox.font", font(10))
    root.option_add("*TCombobox*Listbox.borderWidth", 0)

    style = ttk.Style(root)
    style.theme_use("clam")

    style.configure("Treeview", background=SURFACE, fieldbackground=SURFACE,
                    foreground=TEXT, rowheight=px(38), borderwidth=0,
                    font=font(10), relief="flat")
    style.map("Treeview", background=[("selected", ACCENT_DIM)],
              foreground=[("selected", TEXT)])
    style.configure("Treeview.Heading", background=SURFACE, foreground=MUTED,
                    font=font(9, "semibold"), relief="flat", borderwidth=0,
                    padding=(px(10), px(9)))
    style.map("Treeview.Heading", background=[("active", SURFACE)])
    style.layout("Treeview", [("Treeview.treearea", {"sticky": "nswe"})])

    style.configure("TCombobox", fieldbackground=SURFACE_2, background=SURFACE_2,
                    foreground=TEXT, arrowcolor=MUTED, bordercolor=BORDER,
                    lightcolor=SURFACE_2, darkcolor=SURFACE_2, padding=(px(10), px(7)),
                    arrowsize=px(13), insertcolor=TEXT)
    style.map("TCombobox",
              fieldbackground=[("readonly", SURFACE_2)],
              selectbackground=[("readonly", SURFACE_2)],
              selectforeground=[("readonly", TEXT)],
              bordercolor=[("focus", ACCENT)],
              arrowcolor=[("active", TEXT)])

    for orient in ("Vertical", "Horizontal"):
        style.configure(f"{orient}.TScrollbar", gripcount=0, background=SURFACE_3,
                        troughcolor=BG, bordercolor=BG, lightcolor=SURFACE_3,
                        darkcolor=SURFACE_3, arrowcolor=MUTED, arrowsize=px(11),
                        relief="flat")
        style.map(f"{orient}.TScrollbar", background=[("active", BORDER_STRONG)])


def place_window(root, width, height, min_width, min_height):
    """Size the main window and centre it on the screen."""
    width, height = px(width), px(height)
    screen_w, screen_h = root.winfo_screenwidth(), root.winfo_screenheight()
    width, height = min(width, screen_w - 40), min(height, screen_h - 80)
    x = (screen_w - width) // 2
    y = max(0, (screen_h - height) // 2 - 20)
    root.geometry(f"{width}x{height}+{x}+{y}")
    root.minsize(px(min_width), px(min_height))
