"""The window shell: sidebar navigation, page header, switching screens.

Owner: Member 2
"""

import tkinter as tk

import auth
from gui import theme, widgets

# role -> list of (route name, menu text, icon)
NAV = {
    "admin": [
        ("reports", "Overview", "report"),
        ("questions", "Question bank", "book"),
        ("exams", "Exams", "list"),
        ("users", "Users", "users"),
    ],
    "student": [
        ("student_home", "My exams", "list"),
        ("history", "My results", "history"),
    ],
}

# keys the exam screen binds - cleared whenever the screen changes
SCREEN_KEYS = ("<Key>", "<Left>", "<Right>", "<Return>")


def go(app, route, *args):
    """Switch to another screen, e.g. go(app, "questions")."""
    app["routes"][route](app, *args)


def clear(app):
    """Remove the current screen from the window."""
    root = app["root"]
    for seq in SCREEN_KEYS:
        root.unbind(seq)
    for child in root.winfo_children():
        # pop-up windows close themselves; a notice ("Q031 saved") must
        # survive the redraw that usually follows it
        if not isinstance(child, tk.Toplevel) and child is not app.get("toast"):
            child.destroy()


def page(app, active, title, subtitle="", scroll=False):
    """Build sidebar + header for a screen. Returns (actions, body):
    put header buttons in `actions` and the screen's content in `body`."""
    clear(app)
    shell = tk.Frame(app["root"], bg=theme.BG)
    shell.pack(fill="both", expand=True)

    sidebar(app, shell, active).pack(side="left", fill="y")
    tk.Frame(shell, bg=theme.BORDER, width=1).pack(side="left", fill="y")

    main = tk.Frame(shell, bg=theme.BG)
    main.pack(side="left", fill="both", expand=True)

    header = tk.Frame(main, bg=theme.BG)
    header.pack(fill="x", padx=theme.px(36), pady=(theme.px(30), theme.px(22)))
    text = tk.Frame(header, bg=theme.BG)
    text.pack(side="left", fill="x", expand=True)
    widgets.label(text, title, 20, "semibold").pack(anchor="w")
    if subtitle:
        widgets.label(text, subtitle, 10, color=theme.MUTED).pack(anchor="w", pady=(theme.px(2), 0))
    actions = tk.Frame(header, bg=theme.BG)
    actions.pack(side="right", anchor="s")

    if scroll:
        container, inner = widgets.scrollable(main)
        container.pack(fill="both", expand=True)
        body = tk.Frame(inner, bg=theme.BG)
        body.pack(fill="both", expand=True, padx=theme.px(36), pady=(0, theme.px(30)))
    else:
        body = tk.Frame(main, bg=theme.BG)
        body.pack(fill="both", expand=True, padx=theme.px(36), pady=(0, theme.px(30)))

    toast = app.get("toast")
    if toast is not None and toast.winfo_exists():
        toast.lift()  # keep the notice on top of the new page
    return actions, body


def sidebar(app, parent, active):
    user = app["user"]
    bar = tk.Frame(parent, bg=theme.SIDEBAR, width=theme.px(236))
    bar.pack_propagate(False)

    # brand
    brand = tk.Frame(bar, bg=theme.SIDEBAR)
    brand.pack(fill="x", padx=theme.px(20), pady=(theme.px(24), theme.px(30)))
    logo = tk.Frame(brand, bg=theme.ACCENT, width=theme.px(36), height=theme.px(36))
    logo.pack_propagate(False)
    logo.pack(side="left")
    widgets.icon_label(logo, "cap", 14, "#ffffff").pack(expand=True)
    names = tk.Frame(brand, bg=theme.SIDEBAR)
    names.pack(side="left", padx=(theme.px(12), 0))
    widgets.label(names, "Online Exam", 12, "semibold").pack(anchor="w")
    widgets.label(names, "Examination System", 8, color=theme.MUTED).pack(anchor="w")

    widgets.label(bar, "MENU", 8, "semibold", theme.FAINT).pack(
        anchor="w", padx=theme.px(24), pady=(0, theme.px(8)))
    for route, text, icon_name in NAV[user["role"]]:
        nav_item(app, bar, route, text, icon_name, route == active)

    # signed-in user, pinned to the bottom
    account = tk.Frame(bar, bg=theme.SIDEBAR)
    account.pack(side="bottom", fill="x", padx=theme.px(16), pady=theme.px(18))
    tk.Frame(bar, bg=theme.BORDER, height=1).pack(side="bottom", fill="x")

    avatar = tk.Frame(account, bg=theme.ACCENT_DIM, width=theme.px(36), height=theme.px(36))
    avatar.pack_propagate(False)
    avatar.pack(side="left")
    widgets.label(avatar, auth.initials(user["name"]), 10, "bold", theme.ACCENT_TEXT).pack(expand=True)

    who = tk.Frame(account, bg=theme.SIDEBAR)
    who.pack(side="left", padx=(theme.px(10), 0), fill="x", expand=True)
    widgets.label(who, user["name"], 10, "semibold").pack(anchor="w")
    role_text = "Instructor" if user["role"] == "admin" else f"Student · {user['user_id']}"
    widgets.label(who, role_text, 8, color=theme.MUTED).pack(anchor="w")

    logout = widgets.icon_label(account, "logout", 12, theme.MUTED, cursor="hand2")
    logout.pack(side="right")
    logout.bind("<Enter>", lambda _e: logout.configure(fg=theme.DANGER))
    logout.bind("<Leave>", lambda _e: logout.configure(fg=theme.MUTED))
    logout.bind("<Button-1>", lambda _e: log_out(app))
    return bar


def nav_item(app, bar, route, text, icon_name, active):
    bg = theme.SURFACE_2 if active else theme.SIDEBAR
    item = tk.Frame(bar, bg=bg, cursor="hand2")
    item.pack(fill="x", padx=theme.px(12), pady=theme.px(1))
    indicator = tk.Frame(item, bg=theme.ACCENT if active else bg, width=theme.px(3))
    indicator.pack(side="left", fill="y")
    icon = widgets.icon_label(item, icon_name, 12, theme.ACCENT_TEXT if active else theme.MUTED)
    icon.pack(side="left", padx=(theme.px(12), theme.px(12)), pady=theme.px(10))
    words = widgets.label(item, text, 10, "semibold" if active else "normal",
                          theme.TEXT if active else theme.MUTED)
    words.pack(side="left")

    parts = (item, indicator, icon, words)

    def hover(on):
        if active:
            return
        colour = theme.SURFACE_2 if on else theme.SIDEBAR
        for part in parts:
            part.configure(bg=colour)
        words.configure(fg=theme.TEXT if on else theme.MUTED)

    for part in parts:
        part.bind("<Enter>", lambda _e: hover(True))
        part.bind("<Leave>", lambda _e: hover(False))
        part.bind("<Button-1>", lambda _e: go(app, route))


def log_out(app):
    app["user"] = None
    go(app, "login")
