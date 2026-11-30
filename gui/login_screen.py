"""Login screen - main algorithm steps 3 to 8.

Owner: Member 2
"""

import tkinter as tk

import auth
from gui import layout, theme, widgets

DEMO_ACCOUNTS = [("Instructor", "admin", "admin123"), ("Student", "s001", "pass123")]


def show(app):
    layout.clear(app)
    root = app["root"]

    screen = tk.Frame(root, bg=theme.BG)
    screen.pack(fill="both", expand=True)

    art = tk.Canvas(screen, bg=theme.BG, highlightthickness=0, bd=0)
    art.pack(side="left", fill="both", expand=True)
    art.bind("<Configure>", lambda _e: draw_brand_panel(art))

    tk.Frame(screen, bg=theme.BORDER, width=1).pack(side="left", fill="y")
    right = tk.Frame(screen, bg=theme.BG, width=theme.px(500))
    right.pack(side="right", fill="y")
    right.pack_propagate(False)

    form = tk.Frame(right, bg=theme.BG)
    form.place(relx=0.5, rely=0.5, anchor="center", width=theme.px(360))

    widgets.label(form, "Welcome back", 22, "semibold").pack(anchor="w")
    widgets.label(form, "Sign in with your user ID and password.", 10,
                  color=theme.MUTED).pack(anchor="w", pady=(theme.px(4), theme.px(28)))

    id_frame, id_entry = widgets.field(form, "User ID", icon_name="users")
    id_frame.pack(fill="x")
    pw_frame, pw_entry = widgets.field(form, "Password", show="•", icon_name="lock")
    pw_frame.pack(fill="x", pady=(theme.px(16), 0))

    message = widgets.label(form, "", 9, color=theme.DANGER, wraplength=theme.px(360))
    message.pack(anchor="w", fill="x", pady=(theme.px(12), theme.px(6)))

    state = {"attempts": 0}

    def sign_in():
        user = auth.find_user(app["data"]["users"], id_entry.get(), pw_entry.get())
        if user is not None:
            app["user"] = user
            layout.go(app, "reports" if user["role"] == "admin" else "student_home")
            return

        state["attempts"] += 1
        left = auth.MAX_ATTEMPTS - state["attempts"]
        if left == 0:
            widgets.alert(app, "Too many failed attempts",
                          "You entered a wrong password 3 times. "
                          "The program will now close.", "error")
            root.destroy()
            return
        word = "attempt" if left == 1 else "attempts"
        message.configure(text=f"Wrong user ID or password. {left} {word} left.")
        pw_entry.delete(0, "end")
        pw_entry.focus_set()

    widgets.button(form, "Sign in", sign_in, "primary", pady=11, size=11).pack(fill="x")
    root.bind("<Return>", lambda _e: sign_in())

    # demo accounts - click one to fill in the boxes
    widgets.divider(form, 22)
    widgets.label(form, "DEMO ACCOUNTS  ·  click to fill in", 8, "semibold",
                  theme.FAINT).pack(anchor="w", pady=(0, theme.px(8)))
    for role, user_id, password in DEMO_ACCOUNTS:
        demo_row(form, role, user_id, password, id_entry, pw_entry)

    id_entry.focus_set()


def demo_row(form, role, user_id, password, id_entry, pw_entry):
    row = tk.Frame(form, bg=theme.SURFACE, highlightthickness=1,
                   highlightbackground=theme.BORDER, cursor="hand2")
    row.pack(fill="x", pady=theme.px(3))
    role_label = widgets.label(row, role, 9, "semibold", theme.MUTED, width=10)
    role_label.pack(side="left", padx=(theme.px(12), 0), pady=theme.px(8))
    details = widgets.label(row, f"{user_id}  /  {password}", 9)
    details.pack(side="left")

    def fill(_event):
        id_entry.delete(0, "end")
        id_entry.insert(0, user_id)
        pw_entry.delete(0, "end")
        pw_entry.insert(0, password)
        pw_entry.focus_set()

    for part in (row, role_label, details):
        part.bind("<Button-1>", fill)
        part.bind("<Enter>", lambda _e: row.configure(highlightbackground=theme.ACCENT))
        part.bind("<Leave>", lambda _e: row.configure(highlightbackground=theme.BORDER))


def blend(colour_a, colour_b, amount):
    """Mix two '#rrggbb' colours. amount 0 gives colour_a, 1 gives colour_b."""
    a = [int(colour_a[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(colour_b[i:i + 2], 16) for i in (1, 3, 5)]
    mixed = [round(a[i] + (b[i] - a[i]) * amount) for i in range(3)]
    return "#" + "".join(f"{value:02x}" for value in mixed)


def draw_brand_panel(canvas):
    """The illustrated left half: gradient, dot grid, a sample exam card and a headline."""
    canvas.delete("all")
    width, height = canvas.winfo_width(), canvas.winfo_height()
    px = theme.px

    # background gradient, top to bottom
    steps = 60
    for step in range(steps):
        top = height * step // steps
        bottom = height * (step + 1) // steps
        colour = blend("#191c3d", theme.BG, step / (steps - 1))
        canvas.create_rectangle(0, top, width, bottom + 1, fill=colour, width=0)

    # dot grid
    gap = px(28)
    for x in range(gap, width, gap):
        for y in range(gap, height, gap):
            canvas.create_rectangle(x, y, x + 2, y + 2, fill="#232847", width=0)

    # logo
    canvas.create_rectangle(px(48), px(44), px(84), px(80), fill=theme.ACCENT, width=0)
    canvas.create_text(px(66), px(62), text=theme.icon("cap"), font=theme.icon_font(14), fill="#ffffff")
    canvas.create_text(px(98), px(62), text="Online Exam", anchor="w",
                       font=theme.font(13, "semibold"), fill=theme.TEXT)

    # sample exam card (drawn from rectangles so it stays sharp)
    card_w, card_h = px(400), px(262)
    left = (width - card_w) // 2
    top = max(px(120), int(height * 0.36) - card_h // 2)
    canvas.create_rectangle(left + px(10), top + px(12), left + card_w + px(10), top + card_h + px(12),
                            fill="#0a0c12", width=0)
    canvas.create_rectangle(left, top, left + card_w, top + card_h, fill=theme.SURFACE,
                            outline=theme.BORDER_STRONG)
    canvas.create_text(left + px(22), top + px(26), text="QUESTION 3 OF 7", anchor="w",
                       font=theme.font(8, "semibold"), fill=theme.ACCENT_TEXT)
    canvas.create_rectangle(left + card_w - px(88), top + px(14), left + card_w - px(18), top + px(38),
                            fill=theme.SURFACE_2, outline=theme.BORDER_STRONG)
    canvas.create_text(left + card_w - px(53), top + px(26), text="08:42",
                       font=theme.font(9, "bold"), fill=theme.TEXT)
    canvas.create_text(left + px(22), top + px(60), text="What does [1, 2, 3][-1] return?",
                       anchor="w", font=theme.font(12, "semibold"), fill=theme.TEXT)

    options = ["1", "3", "-1", "An error"]
    for number, option in enumerate(options):
        y = top + px(86) + number * px(40)
        selected = number == 1
        canvas.create_rectangle(left + px(22), y, left + card_w - px(22), y + px(32),
                                fill=theme.ACCENT_DIM if selected else theme.SURFACE_2,
                                outline=theme.ACCENT if selected else theme.BORDER)
        canvas.create_rectangle(left + px(30), y + px(6), left + px(50), y + px(26),
                                fill=theme.ACCENT if selected else theme.SURFACE_3, width=0)
        canvas.create_text(left + px(40), y + px(16), text="ABCD"[number],
                           font=theme.font(8, "bold"), fill="#ffffff" if selected else theme.MUTED)
        canvas.create_text(left + px(62), y + px(16), text=option, anchor="w",
                           font=theme.font(10), fill=theme.TEXT)

    # headline and feature list, anchored to the bottom
    base = height - px(56)
    features = ["Timed exams that submit themselves", "Instant marking with answer review",
                "Reports on the questions your class misses"]
    for number, feature in enumerate(reversed(features)):
        y = base - number * px(28)
        canvas.create_text(px(56), y, text=theme.icon("check"), anchor="w",
                           font=theme.icon_font(10), fill=theme.SUCCESS)
        canvas.create_text(px(80), y, text=feature, anchor="w", font=theme.font(10), fill=theme.MUTED)
    canvas.create_text(px(56), base - px(104), text="Exams that mark themselves.", anchor="sw",
                       font=theme.font(24, "semibold"), fill=theme.TEXT)
