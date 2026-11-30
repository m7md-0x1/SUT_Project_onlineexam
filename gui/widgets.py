"""Reusable interface pieces: buttons, input fields, cards, tables, dialogs.

Owner: Member 1

Tkinter's built-in widgets look dated, so every screen builds its controls
through these functions instead. That keeps the whole program consistent.
"""

import tkinter as tk
from tkinter import ttk

from gui import theme

# kind: (background, hover background, text colour, border colour)
BUTTON_STYLES = {
    "primary": (theme.ACCENT, theme.ACCENT_HOVER, "#ffffff", theme.ACCENT),
    "secondary": (theme.SURFACE_2, theme.SURFACE_3, theme.TEXT, theme.BORDER_STRONG),
    "danger": (theme.DANGER_DIM, theme.DANGER_HOVER, theme.DANGER, "#4a2226"),
    "success": ("#059669", "#10b981", "#ffffff", "#059669"),
    "ghost": (None, theme.SURFACE_2, theme.MUTED, None),
}

CHIP_STYLES = {
    "neutral": (theme.SURFACE_3, theme.MUTED),
    "accent": (theme.ACCENT_DIM, theme.ACCENT_TEXT),
    "success": (theme.SUCCESS_DIM, theme.SUCCESS),
    "danger": (theme.DANGER_DIM, theme.DANGER),
    "warning": (theme.WARNING_DIM, theme.WARNING),
}


# ---------------------------------------------------------------- text

def label(parent, text, size=10, weight="normal", color=theme.TEXT, **options):
    """A text label that takes the background colour of its parent."""
    options.setdefault("bg", parent.cget("bg"))
    return tk.Label(parent, text=text, font=theme.font(size, weight), fg=color,
                    justify="left", anchor="w", **options)


def icon_label(parent, icon_name, size=12, color=theme.MUTED, **options):
    options.setdefault("bg", parent.cget("bg"))
    return tk.Label(parent, text=theme.icon(icon_name), font=theme.icon_font(size),
                    fg=color, **options)


def chip(parent, text, kind="neutral", size=8):
    """A small coloured pill, e.g. PASS / FAIL / easy."""
    bg, fg = CHIP_STYLES[kind]
    return tk.Label(parent, text=text, font=theme.font(size, "semibold"), bg=bg, fg=fg,
                    padx=theme.px(8), pady=theme.px(2))


def divider(parent, pady=12):
    line = tk.Frame(parent, bg=theme.BORDER, height=1)
    line.pack(fill="x", pady=theme.px(pady))
    return line


# ---------------------------------------------------------------- buttons

def button(parent, text, command, kind="primary", icon_name=None, size=10, padx=16, pady=8):
    """A flat button with a hover colour. Returns its outer frame."""
    bg, hover_bg, fg, border = BUTTON_STYLES[kind]
    if bg is None:
        bg = parent.cget("bg")
    if border is None:
        border = bg

    frame = tk.Frame(parent, bg=bg, highlightthickness=1, highlightbackground=border,
                     cursor="hand2")
    inner = tk.Frame(frame, bg=bg)
    inner.pack(expand=True, padx=theme.px(padx), pady=theme.px(pady))
    parts = [frame, inner]
    text_parts = []

    if icon_name is not None:
        icon = tk.Label(inner, text=theme.icon(icon_name), font=theme.icon_font(size), bg=bg, fg=fg)
        icon.pack(side="left", padx=(0, theme.px(8)) if text else 0)
        text_parts.append(icon)
    if text:
        words = tk.Label(inner, text=text, font=theme.font(size, "semibold"), bg=bg, fg=fg)
        words.pack(side="left")
        text_parts.append(words)
    parts.extend(text_parts)

    def paint(background, foreground, outline):
        for part in parts:
            part.configure(bg=background)
        for part in text_parts:
            part.configure(fg=foreground)
        frame.configure(highlightbackground=outline)

    def on_enter(_event):
        if frame.enabled:
            paint(hover_bg, theme.TEXT if kind == "ghost" else fg,
                  hover_bg if kind == "ghost" else border)

    def on_leave(_event):
        if frame.enabled:
            paint(bg, fg, border)

    def on_click(_event):
        if frame.enabled:
            command()

    for part in parts:
        part.bind("<Enter>", on_enter)
        part.bind("<Leave>", on_leave)
        part.bind("<Button-1>", on_click)

    frame.enabled = True
    frame.paint = paint
    frame.normal_colors = (bg, fg, border)
    return frame


def set_enabled(button_frame, enabled):
    """Grey a button out (enabled=False) or bring it back."""
    button_frame.enabled = enabled
    if enabled:
        button_frame.paint(*button_frame.normal_colors)
        button_frame.configure(cursor="hand2")
    else:
        button_frame.paint(theme.SURFACE_2, theme.FAINT, theme.BORDER)
        button_frame.configure(cursor="arrow")


# ---------------------------------------------------------------- inputs

def field(parent, label_text, value="", show=None, icon_name=None, width=None):
    """A labelled text box. Returns (frame, entry)."""
    frame = tk.Frame(parent, bg=parent.cget("bg"))
    if label_text:
        label(frame, label_text, 9, "semibold", theme.MUTED).pack(anchor="w", pady=(0, theme.px(6)))

    box = tk.Frame(frame, bg=theme.SURFACE_2, highlightthickness=1,
                   highlightbackground=theme.BORDER, highlightcolor=theme.ACCENT, cursor="xterm")
    box.pack(fill="x")
    if icon_name is not None:
        icon_label(box, icon_name, 10, theme.FAINT).pack(side="left", padx=(theme.px(12), 0))

    entry = tk.Entry(box, bg=theme.SURFACE_2, fg=theme.TEXT, insertbackground=theme.TEXT,
                     relief="flat", bd=0, highlightthickness=0, font=theme.font(11),
                     selectbackground=theme.ACCENT, selectforeground="#ffffff",
                     show=show or "")
    if width is not None:
        entry.configure(width=width)
    entry.pack(side="left", fill="x", expand=True, padx=theme.px(12), pady=theme.px(9))
    entry.insert(0, value)

    entry.bind("<FocusIn>", lambda _e: box.configure(highlightbackground=theme.ACCENT))
    entry.bind("<FocusOut>", lambda _e: box.configure(highlightbackground=theme.BORDER))
    box.bind("<Button-1>", lambda _e: entry.focus_set())
    return frame, entry


def text_area(parent, label_text, value="", height=3):
    """A labelled multi-line text box. Returns (frame, text_widget)."""
    frame = tk.Frame(parent, bg=parent.cget("bg"))
    label(frame, label_text, 9, "semibold", theme.MUTED).pack(anchor="w", pady=(0, theme.px(6)))
    box = tk.Frame(frame, bg=theme.SURFACE_2, highlightthickness=1, highlightbackground=theme.BORDER,
                   highlightcolor=theme.ACCENT)
    box.pack(fill="x")
    text = tk.Text(box, bg=theme.SURFACE_2, fg=theme.TEXT, insertbackground=theme.TEXT,
                   relief="flat", bd=0, highlightthickness=0, font=theme.font(11),
                   wrap="word", height=height, selectbackground=theme.ACCENT,
                   selectforeground="#ffffff")
    text.pack(fill="x", padx=theme.px(12), pady=theme.px(9))
    text.insert("1.0", value)
    text.bind("<FocusIn>", lambda _e: box.configure(highlightbackground=theme.ACCENT))
    text.bind("<FocusOut>", lambda _e: box.configure(highlightbackground=theme.BORDER))
    return frame, text


def dropdown(parent, label_text, values, variable, width=18, editable=False, on_change=None):
    """A labelled drop-down list. Returns (frame, combobox)."""
    frame = tk.Frame(parent, bg=parent.cget("bg"))
    if label_text:
        label(frame, label_text, 9, "semibold", theme.MUTED).pack(anchor="w", pady=(0, theme.px(6)))
    box = ttk.Combobox(frame, textvariable=variable, values=values, width=width,
                       state="normal" if editable else "readonly", font=theme.font(10))
    box.pack(fill="x")
    if on_change is not None:
        box.bind("<<ComboboxSelected>>", lambda _e: on_change(variable.get()))
    return frame, box


def segmented(parent, options, variable, on_change=None):
    """A row of joined toggle buttons where one is selected.

    options is a list of (value, label) pairs.
    """
    frame = tk.Frame(parent, bg=theme.SURFACE_2, highlightthickness=1,
                     highlightbackground=theme.BORDER)
    labels = {}

    def refresh():
        for value, item in labels.items():
            selected = variable.get() == value
            item.configure(bg=theme.ACCENT_DIM if selected else theme.SURFACE_2,
                           fg=theme.ACCENT_TEXT if selected else theme.MUTED)

    def pick(value):
        variable.set(value)
        refresh()
        if on_change is not None:
            on_change(value)

    for value, text in options:
        item = tk.Label(frame, text=text, font=theme.font(9, "semibold"), cursor="hand2",
                        padx=theme.px(13), pady=theme.px(6))
        item.pack(side="left", padx=theme.px(2), pady=theme.px(2))
        item.bind("<Button-1>", lambda _e, v=value: pick(v))
        labels[value] = item

    refresh()
    return frame


# ---------------------------------------------------------------- containers

def card(parent, padding=20, bg=theme.SURFACE):
    """A bordered panel. Returns (outer, inner) - put content in inner."""
    outer = tk.Frame(parent, bg=bg, highlightthickness=1, highlightbackground=theme.BORDER)
    inner = tk.Frame(outer, bg=bg)
    inner.pack(fill="both", expand=True, padx=theme.px(padding), pady=theme.px(padding))
    return outer, inner


def scrollable(parent, bg=theme.BG):
    """A frame that scrolls vertically. Returns (container, inner)."""
    container = tk.Frame(parent, bg=bg)
    canvas = tk.Canvas(container, bg=bg, highlightthickness=0, bd=0)
    bar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
    inner = tk.Frame(canvas, bg=bg)
    window_id = canvas.create_window((0, 0), window=inner, anchor="nw")
    canvas.configure(yscrollcommand=bar.set)
    canvas.scroll_canvas = canvas  # marks this canvas for the mouse-wheel handler

    def update(_event=None):
        canvas.configure(scrollregion=(0, 0, inner.winfo_reqwidth(), inner.winfo_reqheight()))
        if inner.winfo_reqheight() > canvas.winfo_height() + 1:
            bar.pack(side="right", fill="y", before=canvas)
        else:
            bar.pack_forget()
            canvas.yview_moveto(0)

    def fit_width(event):
        canvas.itemconfigure(window_id, width=event.width)
        update()

    inner.bind("<Configure>", update)
    canvas.bind("<Configure>", fit_width)
    canvas.pack(side="left", fill="both", expand=True)
    return container, inner


def install_mousewheel(root):
    """One wheel handler for the whole app: scrolls whichever scrollable
    area is under the mouse pointer."""

    def on_wheel(event):
        widget = root.winfo_containing(event.x_root, event.y_root)
        while widget is not None:
            if isinstance(widget, (ttk.Treeview, tk.Text)):
                return  # these scroll themselves
            canvas = getattr(widget, "scroll_canvas", None)
            if canvas is not None:
                if canvas.yview() != (0.0, 1.0):
                    steps = max(1, abs(event.delta) // 120)
                    canvas.yview_scroll(-steps if event.delta > 0 else steps, "units")
                return
            widget = widget.master

    root.bind_all("<MouseWheel>", on_wheel)


def table(parent, columns, height=8):
    """A styled table. columns is a list of (key, heading, width, anchor).
    The last column stretches. Returns (frame, tree)."""
    frame = tk.Frame(parent, bg=theme.SURFACE, highlightthickness=1,
                     highlightbackground=theme.BORDER)
    keys = [column[0] for column in columns]
    tree = ttk.Treeview(frame, columns=keys, show="headings", height=height,
                        selectmode="browse")
    for number, (key, heading, width, anchor) in enumerate(columns):
        tree.heading(key, text=heading.upper(), anchor=anchor)
        tree.column(key, width=theme.px(width), minwidth=theme.px(40), anchor=anchor,
                    stretch=(number == len(columns) - 1))
    bar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=bar.set)
    tree.pack(side="left", fill="both", expand=True, padx=(theme.px(6), 0), pady=theme.px(4))
    bar.pack(side="right", fill="y")
    return frame, tree


def fill_table(tree, rows):
    """Replace the table's rows. rows is a list of (row_id, values)."""
    tree.delete(*tree.get_children())
    for row_id, values in rows:
        tree.insert("", "end", iid=row_id, values=values)


def stat_tile(parent, title, value, note="", color=theme.TEXT):
    """A card showing one headline number."""
    outer, inner = card(parent, padding=18)
    label(inner, title.upper(), 8, "semibold", theme.MUTED).pack(anchor="w")
    outer.value_label = label(inner, str(value), 22, "bold", color)
    outer.value_label.pack(anchor="w", pady=(theme.px(4), 0))
    outer.note_label = None
    if note:
        outer.note_label = label(inner, note, 9, color=theme.FAINT)
        outer.note_label.pack(anchor="w")
    return outer


def set_tile(tile, value, note=None, color=None):
    """Change the number (and optionally note/colour) shown on a stat tile."""
    tile.value_label.configure(text=str(value))
    if color is not None:
        tile.value_label.configure(fg=color)
    if note is not None and tile.note_label is not None:
        tile.note_label.configure(text=note)


def tile_row(parent, tiles):
    """Lay out stat tiles in one evenly spaced row.
    tiles is a list of (title, value, note, colour)."""
    row = tk.Frame(parent, bg=parent.cget("bg"))
    row.tiles = []
    for column, (title, value, note, color) in enumerate(tiles):
        tile = stat_tile(row, title, value, note, color)
        tile.grid(row=0, column=column, sticky="nsew",
                  padx=(0 if column == 0 else theme.px(14), 0))
        row.grid_columnconfigure(column, weight=1, uniform="tiles")
        row.tiles.append(tile)
    return row


def progress_bar(parent, fraction, color=theme.ACCENT, height=8, marker=None,
                 track=theme.SURFACE_3):
    """A horizontal bar filled to `fraction` (0-1). `marker` draws a thin
    line at another fraction, e.g. the pass mark. Call bar.set_fraction(f)
    (or bar.set_fraction(f, new_colour)) to change it later."""
    canvas = tk.Canvas(parent, height=theme.px(height), bg=parent.cget("bg"),
                       highlightthickness=0, bd=0)
    state = {"fraction": fraction, "color": color}

    def draw(_event=None):
        canvas.delete("all")
        width = canvas.winfo_width()
        h = theme.px(height)
        canvas.create_rectangle(0, 0, width, h, fill=track, width=0)
        filled = int(width * max(0, min(1, state["fraction"])))
        if filled > 0:
            canvas.create_rectangle(0, 0, filled, h, fill=state["color"], width=0)
        if marker is not None:
            x = int(width * marker)
            canvas.create_rectangle(x - 1, 0, x + 1, h, fill=theme.TEXT, width=0)

    def set_fraction(value, new_color=None):
        state["fraction"] = value
        if new_color is not None:
            state["color"] = new_color
        draw()

    canvas.bind("<Configure>", draw)
    canvas.set_fraction = set_fraction
    return canvas


def empty_state(parent, icon_name, title, message):
    """A friendly message for an empty list."""
    frame = tk.Frame(parent, bg=parent.cget("bg"))
    icon_label(frame, icon_name, 26, theme.FAINT).pack(pady=(theme.px(30), theme.px(10)))
    label(frame, title, 12, "semibold").pack()
    label(frame, message, 10, color=theme.MUTED).pack(pady=(theme.px(4), theme.px(30)))
    return frame


# ---------------------------------------------------------------- pop-ups

def dialog(app, title, width=460):
    """Create a hidden pop-up window. Fill `body`, then call open_dialog()."""
    top = tk.Toplevel(app["root"])
    top.withdraw()
    top.title(title)
    top.configure(bg=theme.SURFACE)
    top.resizable(False, False)
    top.transient(app["root"])
    top.minsize(theme.px(width), 1)
    body = tk.Frame(top, bg=theme.SURFACE)
    body.pack(fill="both", expand=True, padx=theme.px(28), pady=theme.px(24))
    top.bind("<Escape>", lambda _e: top.destroy())
    return top, body


def open_dialog(app, top):
    """Centre a dialog over the main window and show it."""
    root = app["root"]
    top.update_idletasks()
    width, height = top.winfo_reqwidth(), top.winfo_reqheight()
    x = root.winfo_rootx() + (root.winfo_width() - width) // 2
    y = root.winfo_rooty() + (root.winfo_height() - height) // 2
    top.geometry(f"+{max(0, x)}+{max(0, y)}")
    top.deiconify()
    theme.dark_title_bar(top)
    top.grab_set()
    top.focus_set()


def dialog_header(body, icon_name, title, color=theme.ACCENT_TEXT):
    row = tk.Frame(body, bg=body.cget("bg"))
    row.pack(fill="x", pady=(0, theme.px(10)))
    icon_label(row, icon_name, 15, color).pack(side="left", padx=(0, theme.px(12)))
    label(row, title, 14, "semibold").pack(side="left")
    return row


def button_row(body):
    """A right-aligned row for dialog buttons (pack buttons with side='right')."""
    row = tk.Frame(body, bg=body.cget("bg"))
    row.pack(fill="x", pady=(theme.px(22), 0))
    return row


def confirm(app, title, message, ok_text="Confirm", kind="primary", icon_name="info"):
    """Ask a yes/no question. Returns True if the user confirms."""
    top, body = dialog(app, title, 440)
    color = theme.DANGER if kind == "danger" else theme.ACCENT_TEXT
    dialog_header(body, icon_name, title, color)
    label(body, message, 10, color=theme.MUTED, wraplength=theme.px(390)).pack(anchor="w")

    result = {"ok": False}

    def accept():
        result["ok"] = True
        top.destroy()

    row = button_row(body)
    button(row, ok_text, accept, kind).pack(side="right")
    button(row, "Cancel", top.destroy, "secondary").pack(side="right", padx=(0, theme.px(10)))
    top.bind("<Return>", lambda _e: accept())
    open_dialog(app, top)
    app["root"].wait_window(top)
    return result["ok"]


def alert(app, title, message, kind="info"):
    """Show a message with a single OK button."""
    top, body = dialog(app, title, 420)
    icons = {"info": ("info", theme.ACCENT_TEXT), "error": ("error_circle", theme.DANGER),
             "warning": ("warning", theme.WARNING), "success": ("ok_circle", theme.SUCCESS)}
    icon_name, color = icons[kind]
    dialog_header(body, icon_name, title, color)
    label(body, message, 10, color=theme.MUTED, wraplength=theme.px(370)).pack(anchor="w")
    row = button_row(body)
    button(row, "OK", top.destroy, "primary").pack(side="right")
    top.bind("<Return>", lambda _e: top.destroy())
    open_dialog(app, top)
    app["root"].wait_window(top)


def toast(app, message, kind="success", position="corner"):
    """A small notice that disappears by itself. position is "corner"
    (bottom right) or "top" (top centre, used during an exam)."""
    root = app["root"]
    old = app.get("toast")
    if old is not None and old.winfo_exists():
        old.destroy()

    icons = {"success": ("ok_circle", theme.SUCCESS), "error": ("error_circle", theme.DANGER),
             "info": ("info", theme.ACCENT_TEXT)}
    icon_name, color = icons[kind]
    frame = tk.Frame(root, bg=theme.SURFACE_3, highlightthickness=1,
                     highlightbackground=theme.BORDER_STRONG)
    icon_label(frame, icon_name, 12, color, bg=theme.SURFACE_3).pack(
        side="left", padx=(theme.px(14), theme.px(10)), pady=theme.px(12))
    label(frame, message, 10, bg=theme.SURFACE_3).pack(side="left", padx=(0, theme.px(18)))
    if position == "top":
        frame.place(relx=0.5, y=theme.px(88), anchor="n")
    else:
        frame.place(relx=1.0, rely=1.0, x=-theme.px(24), y=-theme.px(24), anchor="se")
    frame.lift()
    app["toast"] = frame
    root.after(2800, lambda: frame.winfo_exists() and frame.destroy())
