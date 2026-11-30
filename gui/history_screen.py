"""My results: every exam the student has taken.

Owner: Member 1
"""

import os
import tkinter as tk

import exam_run
import exams
import storage
from gui import layout, theme, widgets


def show(app):
    data = app["data"]
    user = app["user"]
    mine = [a for a in data["results"] if a["student_id"] == user["user_id"]]
    mine.sort(key=lambda attempt: attempt["timestamp"], reverse=True)

    actions, body = layout.page(app, "history", "My results",
                                f"{len(mine)} exam{'s' if len(mine) != 1 else ''} completed")

    if len(mine) == 0:
        widgets.empty_state(body, "history", "No results yet",
                            "Finish an exam and your result will appear here.").pack(fill="x")
        widgets.button(body, "Go to my exams", lambda: layout.go(app, "student_home"),
                       "primary", "right").pack()
        return

    percents = [a["percent"] for a in mine]
    widgets.tile_row(body, [
        ("Exams taken", len(mine), "", theme.TEXT),
        ("Average", f"{round(sum(percents) / len(percents), 1)}%", "", theme.ACCENT_TEXT),
        ("Best", f"{max(percents)}%", "", theme.SUCCESS),
        ("Passed", f"{len([a for a in mine if a['status'] == 'PASS'])} / {len(mine)}", "", theme.TEXT),
    ]).pack(fill="x")

    toolbar = tk.Frame(body, bg=theme.BG)
    toolbar.pack(fill="x", pady=(theme.px(28), theme.px(12)))
    widgets.label(toolbar, "All attempts", 14, "semibold").pack(side="left")

    table_frame, tree = widgets.table(body, [
        ("exam", "Exam", 230, "w"), ("subject", "Subject", 160, "w"), ("score", "Score", 90, "center"),
        ("percent", "Percent", 90, "center"), ("result", "Result", 80, "center"),
        ("date", "Submitted", 150, "w")], height=8)
    table_frame.pack(fill="both", expand=True)

    rows = []
    for number, attempt in enumerate(mine):
        exam = exams.find_exam(data["exams"], attempt["exam_code"])
        rows.append((str(number), (exam["title"], exam["subject"], f"{attempt['score']} / {attempt['total']}",
                                   f"{attempt['percent']}%", attempt["status"], attempt["timestamp"])))
    widgets.fill_table(tree, rows)
    widgets.label(body, "Double-click a row to review your answers.", 9,
                  color=theme.FAINT).pack(anchor="w", pady=(theme.px(10), 0))

    def selected_attempt():
        chosen = tree.selection()
        return mine[int(chosen[0])] if chosen else None

    def view():
        attempt = selected_attempt()
        if attempt is not None:
            layout.go(app, "result", attempt, "history")

    def export():
        attempt = selected_attempt()
        if attempt is None:
            return
        exam = exams.find_exam(data["exams"], attempt["exam_code"])
        review = exam_run.mark(exam, exams.exam_questions(exam, data["questions"]), attempt["answers"])[4]
        path = storage.export_result_slip(attempt, exam, user["name"], review)
        widgets.toast(app, f"Saved to exports/{os.path.basename(path)}")

    export_button = widgets.button(toolbar, "Export slip", export, "secondary", "download")
    export_button.pack(side="right")
    view_button = widgets.button(toolbar, "View answers", view, "secondary", "list")
    view_button.pack(side="right", padx=(0, theme.px(10)))

    def update_buttons(_event=None):
        widgets.set_enabled(export_button, selected_attempt() is not None)
        widgets.set_enabled(view_button, selected_attempt() is not None)

    tree.bind("<<TreeviewSelect>>", update_buttons)
    tree.bind("<Double-1>", lambda _e: view())
    update_buttons()
