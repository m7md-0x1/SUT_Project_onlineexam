"""The exam itself - algorithm B (delivery) and the hand-over to algorithm C.

Owner: Member 5

Focus mode: no sidebar, a live countdown, one question at a time, and a
navigator showing which questions are answered.
"""

import tkinter as tk

import exam_run
import exams
import storage
from gui import layout, theme, widgets

LETTERS = "ABCDEF"


def show(app, code):
    data = app["data"]
    root = app["root"]
    user = app["user"]
    exam = exams.find_exam(data["exams"], code)

    # one attempt only - if it already exists, show the result instead
    existing = exam_run.find_attempt(data["results"], user["user_id"], code)
    if existing is not None:
        layout.go(app, "result", existing, "student_home")
        return

    layout.clear(app)
    session = exam_run.start_session(exam, data["questions"], user["user_id"])
    total = len(session["questions"])
    state = {"timer": None, "finished": False, "warned": False, "option_rows": []}

    screen = tk.Frame(root, bg=theme.BG)
    screen.pack(fill="both", expand=True)

    # ---------------------------------------------------------- top bar
    top = tk.Frame(screen, bg=theme.SURFACE)
    top.pack(fill="x")
    bar = tk.Frame(top, bg=theme.SURFACE)
    bar.pack(fill="x", padx=theme.px(28), pady=theme.px(14))

    logo = tk.Frame(bar, bg=theme.ACCENT, width=theme.px(34), height=theme.px(34))
    logo.pack_propagate(False)
    logo.pack(side="left")
    widgets.icon_label(logo, "cap", 13, "#ffffff").pack(expand=True)
    names = tk.Frame(bar, bg=theme.SURFACE)
    names.pack(side="left", padx=(theme.px(12), 0))
    widgets.label(names, exam["title"], 12, "semibold").pack(anchor="w")
    widgets.label(names, f"{exam['subject']}  ·  {total} questions  ·  "
                         f"{exams.total_marks(exam, data['questions'])} marks",
                  9, color=theme.MUTED).pack(anchor="w")

    timer_box = tk.Frame(bar, bg=theme.SURFACE_2, highlightthickness=1,
                         highlightbackground=theme.BORDER_STRONG)
    timer_box.pack(side="right")
    timer_icon = widgets.icon_label(timer_box, "clock", 12, theme.MUTED)
    timer_icon.pack(side="left", padx=(theme.px(14), theme.px(8)), pady=theme.px(8))
    timer_label = widgets.label(timer_box, "--:--", 14, "bold")
    timer_label.pack(side="left", padx=(0, theme.px(16)))
    widgets.label(bar, "TIME LEFT", 8, "semibold", theme.FAINT).pack(side="right", padx=(0, theme.px(12)))

    progress = widgets.progress_bar(screen, 0, theme.ACCENT, height=3, track=theme.SURFACE)
    progress.pack(fill="x")

    main = tk.Frame(screen, bg=theme.BG)
    main.pack(fill="both", expand=True)

    # ---------------------------------------------------------- side panel
    side = tk.Frame(main, bg=theme.SIDEBAR, width=theme.px(290))
    side.pack(side="right", fill="y")
    side.pack_propagate(False)
    tk.Frame(main, bg=theme.BORDER, width=1).pack(side="right", fill="y")
    side_inner = tk.Frame(side, bg=theme.SIDEBAR)
    side_inner.pack(fill="both", expand=True, padx=theme.px(24), pady=theme.px(26))

    widgets.label(side_inner, "QUESTIONS", 8, "semibold", theme.FAINT).pack(anchor="w", pady=(0, theme.px(12)))
    grid = tk.Frame(side_inner, bg=theme.SIDEBAR)
    grid.pack(anchor="w")
    squares = []
    for number in range(total):
        square = tk.Frame(grid, width=theme.px(40), height=theme.px(40), highlightthickness=2,
                          cursor="hand2")
        square.pack_propagate(False)
        square.grid(row=number // 5, column=number % 5, padx=(0, theme.px(8)), pady=(0, theme.px(8)))
        text = tk.Label(square, text=str(number + 1), font=theme.font(10, "semibold"), cursor="hand2")
        text.pack(expand=True)
        for part in (square, text):
            part.bind("<Button-1>", lambda _e, n=number: go_to(n))
        squares.append((square, text))

    legend = tk.Frame(side_inner, bg=theme.SIDEBAR)
    legend.pack(anchor="w", pady=(theme.px(10), 0))
    # (fill, outline, text) - matches how the squares above are drawn
    for fill, outline, text in ((theme.ACCENT_DIM, theme.ACCENT_DIM, "Answered"),
                                (theme.SURFACE, theme.BORDER_STRONG, "Not answered"),
                                (theme.SURFACE, theme.ACCENT, "Current")):
        line = tk.Frame(legend, bg=theme.SIDEBAR)
        line.pack(anchor="w", pady=theme.px(2))
        tk.Frame(line, bg=fill, width=theme.px(12), height=theme.px(12),
                 highlightthickness=2, highlightbackground=outline).pack(side="left")
        widgets.label(line, text, 9, color=theme.MUTED).pack(side="left", padx=(theme.px(8), 0))

    side_bottom = tk.Frame(side_inner, bg=theme.SIDEBAR)
    side_bottom.pack(side="bottom", fill="x")
    answered_big = widgets.label(side_bottom, "", 22, "bold")
    answered_big.pack(anchor="w")
    widgets.label(side_bottom, "questions answered", 9, color=theme.MUTED).pack(anchor="w", pady=(0, theme.px(14)))
    widgets.button(side_bottom, "Submit exam", lambda: submit(False), "success", "check",
                   pady=10).pack(fill="x")
    widgets.label(side_bottom, "Unanswered questions score zero.", 8, color=theme.FAINT).pack(
        anchor="w", pady=(theme.px(8), 0))

    # ---------------------------------------------------------- question area
    content = tk.Frame(main, bg=theme.BG)
    content.pack(side="left", fill="both", expand=True)

    nav = tk.Frame(content, bg=theme.BG)
    nav.pack(side="bottom", fill="x", padx=theme.px(64), pady=(0, theme.px(28)))
    tk.Frame(content, bg=theme.BORDER, height=1).pack(side="bottom", fill="x", padx=theme.px(64),
                                                      pady=(0, theme.px(20)))
    prev_button = widgets.button(nav, "Previous", lambda: go_to(session["index"] - 1),
                                 "secondary", "left")
    prev_button.pack(side="left")
    next_holder = tk.Frame(nav, bg=theme.BG)
    next_holder.pack(side="right")
    position_label = widgets.label(nav, "", 10, color=theme.MUTED)
    position_label.pack(expand=True)

    stage = tk.Frame(content, bg=theme.BG)
    stage.pack(fill="both", expand=True, padx=theme.px(64), pady=(theme.px(40), 0))

    # ---------------------------------------------------------- drawing
    def render_question():
        for child in stage.winfo_children():
            child.destroy()
        index = session["index"]
        question = session["questions"][index]

        meta = tk.Frame(stage, bg=theme.BG)
        meta.pack(fill="x")
        widgets.label(meta, f"QUESTION {index + 1} OF {total}", 9, "semibold",
                      theme.ACCENT_TEXT).pack(side="left")
        marks_word = "mark" if question["marks"] == 1 else "marks"
        widgets.chip(meta, f"{question['marks']} {marks_word}", "accent").pack(side="right")
        widgets.chip(meta, question["difficulty"].capitalize(), "neutral").pack(side="right", padx=(0, theme.px(8)))
        if question["type"] == "tf":
            widgets.chip(meta, "True or false", "neutral").pack(side="right", padx=(0, theme.px(8)))

        text = widgets.label(stage, question["text"], 17, "semibold")
        text.pack(anchor="w", fill="x", pady=(theme.px(14), theme.px(26)))

        state["option_rows"] = []
        state["wrap_labels"] = [text]
        for position, option in enumerate(exam_run.displayed_options(session, index)):
            option_row(position, option)
        paint_options()
        rewrap()

        # next / submit button changes on the last question
        for child in next_holder.winfo_children():
            child.destroy()
        if index == total - 1:
            widgets.button(next_holder, "Finish & submit", lambda: submit(False), "success", "check").pack()
        else:
            widgets.button(next_holder, "Next", lambda: go_to(index + 1), "primary", "right").pack()
        widgets.set_enabled(prev_button, index > 0)
        refresh_side()

    def option_row(position, option):
        row = tk.Frame(stage, highlightthickness=1, cursor="hand2")
        row.pack(fill="x", pady=theme.px(5))
        badge = tk.Frame(row, width=theme.px(34), height=theme.px(34))
        badge.pack_propagate(False)
        badge.pack(side="left", padx=theme.px(14), pady=theme.px(12))
        letter = tk.Label(badge, text=LETTERS[position], font=theme.font(10, "bold"))
        letter.pack(expand=True)
        words = tk.Label(row, text=option, font=theme.font(12), justify="left", anchor="w")
        words.pack(side="left", fill="x", expand=True, padx=(0, theme.px(16)))
        state["wrap_labels"].append(words)
        parts = (row, badge, letter, words)
        state["option_rows"].append(parts)
        for part in parts:
            part.bind("<Button-1>", lambda _e: select(position))
            part.bind("<Enter>", lambda _e: hover(position, True))
            part.bind("<Leave>", lambda _e: hover(position, False))

    def paint_options(hovered=None):
        chosen = exam_run.chosen_position(session, session["index"])
        for position, (row, badge, letter, words) in enumerate(state["option_rows"]):
            if position == chosen:
                bg, border, badge_bg, letter_fg = theme.ACCENT_DIM, theme.ACCENT, theme.ACCENT, "#ffffff"
            elif position == hovered:
                bg, border, badge_bg, letter_fg = theme.SURFACE_2, theme.BORDER_STRONG, theme.SURFACE_3, theme.TEXT
            else:
                bg, border, badge_bg, letter_fg = theme.SURFACE, theme.BORDER, theme.SURFACE_3, theme.MUTED
            row.configure(bg=bg, highlightbackground=border)
            words.configure(bg=bg, fg=theme.TEXT)
            badge.configure(bg=badge_bg)
            letter.configure(bg=badge_bg, fg=letter_fg)

    def hover(position, on):
        paint_options(position if on else None)

    def rewrap(_event=None):
        width = stage.winfo_width()
        if width <= 1:
            return
        for number, item in enumerate(state.get("wrap_labels", [])):
            if item.winfo_exists():
                item.configure(wraplength=width - (theme.px(4) if number == 0 else theme.px(90)))

    def refresh_side():
        for number, (square, text) in enumerate(squares):
            answered = session["answers"][number] is not None
            current = number == session["index"]
            bg = theme.ACCENT_DIM if answered else theme.SURFACE
            border = theme.ACCENT if current else (theme.ACCENT_DIM if answered else theme.BORDER)
            square.configure(bg=bg, highlightbackground=border)
            text.configure(bg=bg, fg=theme.ACCENT_TEXT if answered else (theme.TEXT if current else theme.MUTED))
        done = exam_run.answered_count(session)
        answered_big.configure(text=f"{done} / {total}")
        position_label.configure(text=f"{done} of {total} answered")
        progress.set_fraction(done / total if total else 0)

    # ---------------------------------------------------------- actions
    def select(position):
        exam_run.choose(session, session["index"], position)
        paint_options(position)
        refresh_side()

    def go_to(index):
        if 0 <= index < total and not state["finished"]:
            session["index"] = index
            render_question()

    def tick():
        if state["finished"] or not timer_label.winfo_exists():
            return
        left = exam_run.seconds_left(session)
        minutes, seconds = divmod(left, 60)
        timer_label.configure(text=f"{minutes:02d}:{seconds:02d}")

        if left <= 30:
            colour = theme.DANGER
        elif left <= 60 or left <= session["duration_sec"] * 0.2:
            colour = theme.WARNING
        else:
            colour = theme.TEXT
        timer_label.configure(fg=colour)
        timer_icon.configure(fg=colour if colour != theme.TEXT else theme.MUTED)
        timer_box.configure(highlightbackground=colour if colour != theme.TEXT else theme.BORDER_STRONG)

        if left <= 60 and not state["warned"] and session["duration_sec"] > 60:
            state["warned"] = True
            widgets.toast(app, "One minute left", "info", position="top")
        if left == 0:
            submit(True)
            return
        state["timer"] = root.after(500, tick)

    def submit(automatic):
        if state["finished"]:
            return
        if not automatic:
            missing = total - exam_run.answered_count(session)
            if missing > 0:
                message = (f"You have {missing} unanswered question{'s' if missing > 1 else ''}. "
                           "They will score zero. Submit anyway?")
            else:
                message = "All questions are answered. Once submitted, answers cannot be changed."
            if not widgets.confirm(app, "Submit exam?", message, "Submit exam", "success", "check"):
                return
            if state["finished"]:   # time ran out while the question was open
                return

        state["finished"] = True
        if state["timer"] is not None:
            root.after_cancel(state["timer"])
        for window in root.winfo_children():
            if isinstance(window, tk.Toplevel):
                window.destroy()

        attempt = exam_run.finish(session, data["results"])
        storage.save("results", data["results"])
        root.protocol("WM_DELETE_WINDOW", root.destroy)
        layout.go(app, "result", attempt, "student_home", automatic)

    def on_close():
        if widgets.confirm(app, "Leave the exam?", "Closing now submits the answers you have "
                           "given so far. You will not be able to retake it.",
                           "Submit and close", "danger", "warning"):
            submit(True)
            root.destroy()

    def on_key(event):
        key = event.char.lower()
        if key and key in "123456":
            position = int(key) - 1
        elif key and key in "abcdef":
            position = "abcdef".index(key)
        else:
            return
        if position < len(state["option_rows"]):
            select(position)

    def on_enter_key(_event):
        if session["index"] == total - 1:
            submit(False)
        else:
            go_to(session["index"] + 1)

    root.bind("<Key>", on_key)
    root.bind("<Left>", lambda _e: go_to(session["index"] - 1))
    root.bind("<Right>", lambda _e: go_to(session["index"] + 1))
    root.bind("<Return>", on_enter_key)
    root.protocol("WM_DELETE_WINDOW", on_close)
    stage.bind("<Configure>", rewrap)

    render_question()
    tick()
