"""Student home: every exam, with a start button or the student's result.

Owner: Member 5
"""

import tkinter as tk

import exam_run
import exams
from gui import layout, theme, widgets


def show(app):
    data = app["data"]
    user = app["user"]
    first_name = user["name"].split()[0]
    actions, body = layout.page(app, "student_home", "My exams",
                                f"Welcome back, {first_name}. Pick an exam to begin.", scroll=True)

    mine = [a for a in data["results"] if a["student_id"] == user["user_id"]]
    passed = len([a for a in mine if a["status"] == "PASS"])
    average = round(sum(a["percent"] for a in mine) / len(mine), 1) if mine else 0
    widgets.tile_row(body, [
        ("To do", len(data["exams"]) - len(mine), "exams waiting", theme.ACCENT_TEXT),
        ("Completed", len(mine), "exams submitted", theme.TEXT),
        ("Average", f"{average}%" if mine else "—", "your score", theme.TEXT),
        ("Passed", f"{passed} / {len(mine)}" if mine else "—", "", theme.SUCCESS),
    ]).pack(fill="x")

    widgets.label(body, "ALL EXAMS", 8, "semibold", theme.FAINT).pack(
        anchor="w", pady=(theme.px(32), theme.px(12)))

    if len(data["exams"]) == 0:
        widgets.empty_state(body, "list", "No exams yet",
                            "Your instructor has not published any exams.").pack(fill="x")
        return

    grid = tk.Frame(body, bg=theme.BG)
    grid.pack(fill="x")
    for column in range(3):
        grid.grid_columnconfigure(column, weight=1, uniform="cards")
    for number, exam in enumerate(data["exams"]):
        card = exam_card(app, grid, exam)
        card.grid(row=number // 3, column=number % 3, sticky="nsew",
                  padx=(0 if number % 3 == 0 else theme.px(16), 0), pady=(0, theme.px(16)))


def exam_card(app, parent, exam):
    data = app["data"]
    attempt = exam_run.find_attempt(data["results"], app["user"]["user_id"], exam["code"])
    outer, inner = widgets.card(parent, padding=20)

    top = tk.Frame(inner, bg=theme.SURFACE)
    top.pack(fill="x")
    widgets.chip(top, exam["subject"], "accent").pack(side="left")
    if attempt is not None:
        kind = "success" if attempt["status"] == "PASS" else "danger"
        widgets.chip(top, attempt["status"], kind).pack(side="right")

    widgets.label(inner, exam["title"], 13, "semibold").pack(anchor="w", pady=(theme.px(14), theme.px(12)))

    details = [("list", f"{len(exam['question_ids'])} questions  ·  "
                        f"{exams.total_marks(exam, data['questions'])} marks"),
               ("clock", f"{exam['duration_min']} minutes"),
               ("flag", f"Pass mark {exam['pass_mark']}%")]
    for icon_name, text in details:
        line = tk.Frame(inner, bg=theme.SURFACE)
        line.pack(fill="x", pady=theme.px(3))
        widgets.icon_label(line, icon_name, 10, theme.FAINT).pack(side="left", padx=(0, theme.px(10)))
        widgets.label(line, text, 10, color=theme.MUTED).pack(side="left")

    widgets.divider(inner, 14)
    footer = tk.Frame(inner, bg=theme.SURFACE)
    footer.pack(fill="x")
    if attempt is not None:
        colour = theme.SUCCESS if attempt["status"] == "PASS" else theme.DANGER
        widgets.label(footer, f"{attempt['percent']}%", 18, "bold", colour).pack(side="left")
        widgets.button(footer, "View result",
                       lambda: layout.go(app, "result", attempt, "student_home"),
                       "secondary", size=9, padx=12, pady=6).pack(side="right")
    else:
        widgets.button(footer, "Start exam", lambda: confirm_start(app, exam),
                       "primary", "right", padx=14, pady=8).pack(fill="x")
    return outer


def confirm_start(app, exam):
    """Show the rules before the timer starts."""
    data = app["data"]
    top, body = widgets.dialog(app, "Start exam", 470)
    widgets.dialog_header(body, "clock", exam["title"])
    widgets.label(body, "Read this before you begin:", 10, color=theme.MUTED).pack(
        anchor="w", pady=(0, theme.px(10)))

    rules = [
        f"{len(exam['question_ids'])} questions worth {exams.total_marks(exam, data['questions'])} marks.",
        f"You have {exam['duration_min']} minutes. The timer cannot be paused, and the "
        "exam submits itself when it reaches zero.",
        "You can move between questions and change answers until you submit.",
        "Unanswered questions score zero. You get one attempt.",
        "Keyboard: press 1–4 to choose, ← → to move between questions.",
    ]
    for rule in rules:
        line = tk.Frame(body, bg=theme.SURFACE)
        line.pack(fill="x", pady=theme.px(4))
        widgets.icon_label(line, "check", 9, theme.ACCENT_TEXT).pack(side="left", anchor="n",
                                                                     padx=(0, theme.px(10)), pady=theme.px(3))
        widgets.label(line, rule, 10, wraplength=theme.px(390)).pack(side="left", fill="x")

    def begin():
        top.destroy()
        layout.go(app, "exam", exam["code"])

    buttons = widgets.button_row(body)
    widgets.button(buttons, "Start now", begin, "primary", "right").pack(side="right")
    widgets.button(buttons, "Not yet", top.destroy, "secondary").pack(side="right", padx=(0, theme.px(10)))
    top.bind("<Return>", lambda _e: begin())
    widgets.open_dialog(app, top)
