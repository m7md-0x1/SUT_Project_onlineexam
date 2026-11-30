"""Result and answer review - algorithm C, steps 5 and 6.

Owner: Member 5
"""

import os
import tkinter as tk

import auth
import exam_run
import exams
import storage
from gui import layout, theme, widgets


def show(app, attempt, back_route="history", automatic=False):
    data = app["data"]
    exam = exams.find_exam(data["exams"], attempt["exam_code"])
    exam_qs = exams.exam_questions(exam, data["questions"])
    _score, _total, _percent, _status, review = exam_run.mark(exam, exam_qs, attempt["answers"])

    student = auth.get_user(data["users"], attempt["student_id"])
    name = student["name"] if student else attempt["student_id"]
    own = app["user"]["user_id"] == attempt["student_id"]
    passed = attempt["status"] == "PASS"
    colour = theme.SUCCESS if passed else theme.DANGER

    actions, body = layout.page(app, back_route, "Your result" if own else f"{name}'s result",
                                f"{exam['title']}  ·  {exam['subject']}", scroll=True)

    def export():
        path = storage.export_result_slip(attempt, exam, name, review)
        widgets.toast(app, f"Saved to exports/{os.path.basename(path)}")

    widgets.button(actions, "Export slip", export, "secondary", "download").pack(side="right")
    widgets.button(actions, "Back", lambda: layout.go(app, back_route), "ghost", "back").pack(
        side="right", padx=(0, theme.px(10)))

    if automatic:
        banner = tk.Frame(body, bg=theme.WARNING_DIM, highlightthickness=1, highlightbackground="#5a4614")
        banner.pack(fill="x", pady=(0, theme.px(16)))
        widgets.icon_label(banner, "clock", 12, theme.WARNING).pack(side="left", padx=theme.px(16), pady=theme.px(12))
        widgets.label(banner, "Time ran out, so your exam was submitted automatically.",
                      10, color=theme.WARNING).pack(side="left")

    # ----- headline card
    hero, inner = widgets.card(body, padding=28)
    hero.pack(fill="x")
    top = tk.Frame(inner, bg=theme.SURFACE)
    top.pack(fill="x")

    left = tk.Frame(top, bg=theme.SURFACE)
    left.pack(side="left", fill="x", expand=True)
    status_row = tk.Frame(left, bg=theme.SURFACE)
    status_row.pack(anchor="w")
    widgets.icon_label(status_row, "ok_circle" if passed else "error_circle", 16, colour).pack(side="left")
    widgets.label(status_row, "Passed" if passed else "Not passed", 16, "semibold", colour).pack(
        side="left", padx=(theme.px(10), 0))
    widgets.label(left, f"{attempt['score']} out of {attempt['total']} marks", 13).pack(
        anchor="w", pady=(theme.px(10), theme.px(4)))
    minutes, seconds = divmod(attempt.get("time_taken_sec", 0), 60)
    widgets.label(left, f"Pass mark {exam['pass_mark']}%   ·   submitted {attempt['timestamp']}   ·   "
                        f"time {minutes} min {seconds:02d} s", 9, color=theme.MUTED).pack(anchor="w")

    widgets.label(top, f"{attempt['percent']}%", 40, "bold", colour).pack(side="right", anchor="n")

    bar = widgets.progress_bar(inner, attempt["percent"] / 100, colour, height=10,
                               marker=exam["pass_mark"] / 100)
    bar.pack(fill="x", pady=(theme.px(22), theme.px(6)))
    scale_labels(inner, exam["pass_mark"])

    correct = len([item for item in review if item["correct"]])
    blank = len([item for item in review if item["chosen_text"] is None])
    widgets.tile_row(body, [
        ("Correct", correct, "", theme.SUCCESS),
        ("Wrong", len(review) - correct - blank, "", theme.DANGER),
        ("Not answered", blank, "", theme.MUTED),
        ("Questions", len(review), "", theme.TEXT),
    ]).pack(fill="x", pady=(theme.px(16), 0))

    # ----- per-question review
    widgets.label(body, "Answer review", 14, "semibold").pack(anchor="w", pady=(theme.px(30), theme.px(12)))
    wrap_labels = []
    for number, item in enumerate(review, 1):
        wrap_labels.extend(review_card(body, number, item))

    def rewrap(_event=None):
        width = body.winfo_width()
        for item in wrap_labels:
            item.configure(wraplength=max(theme.px(300), width - theme.px(200)))

    body.bind("<Configure>", rewrap)


def scale_labels(parent, pass_mark):
    """0% / pass mark / 100% under the score bar, with the pass-mark label
    sitting exactly under the marker line."""
    canvas = tk.Canvas(parent, height=theme.px(18), bg=theme.SURFACE, highlightthickness=0, bd=0)
    canvas.pack(fill="x")

    def draw(_event=None):
        canvas.delete("all")
        width = canvas.winfo_width()
        y = theme.px(9)
        canvas.create_text(0, y, text="0%", anchor="w", font=theme.font(8), fill=theme.FAINT)
        canvas.create_text(width, y, text="100%", anchor="e", font=theme.font(8), fill=theme.FAINT)
        canvas.create_text(width * pass_mark / 100, y, text=f"pass mark {pass_mark}%",
                           font=theme.font(8, "semibold"), fill=theme.MUTED)

    canvas.bind("<Configure>", draw)


def review_card(parent, number, item):
    outer, inner = widgets.card(parent, padding=18)
    outer.pack(fill="x", pady=(0, theme.px(10)))

    top = tk.Frame(inner, bg=theme.SURFACE)
    top.pack(fill="x")
    widgets.chip(top, f"Q{number}", "neutral").pack(side="left", anchor="n")
    kind = "success" if item["correct"] else "danger"
    widgets.chip(top, f"{item['earned']} / {item['marks']}", kind).pack(side="right", anchor="n")
    question_text = widgets.label(top, item["question"]["text"], 11, "semibold")
    question_text.pack(side="left", fill="x", expand=True, padx=(theme.px(12), theme.px(12)))

    lines = tk.Frame(inner, bg=theme.SURFACE)
    lines.pack(fill="x", pady=(theme.px(10), 0), padx=(theme.px(46), 0))
    wrapped = [question_text]

    if item["chosen_text"] is None:
        wrapped.append(answer_line(lines, "info", theme.FAINT, "Not answered", theme.FAINT))
    else:
        icon_name = "check" if item["correct"] else "close"
        colour = theme.SUCCESS if item["correct"] else theme.DANGER
        wrapped.append(answer_line(lines, icon_name, colour, f"Your answer:  {item['chosen_text']}", theme.TEXT))
    if not item["correct"]:
        wrapped.append(answer_line(lines, "check", theme.SUCCESS,
                                   f"Correct answer:  {item['correct_text']}", theme.SUCCESS))
    return wrapped


def answer_line(parent, icon_name, icon_colour, text, text_colour):
    line = tk.Frame(parent, bg=theme.SURFACE)
    line.pack(fill="x", pady=theme.px(2))
    widgets.icon_label(line, icon_name, 9, icon_colour).pack(side="left", anchor="n",
                                                            pady=theme.px(3), padx=(0, theme.px(10)))
    words = widgets.label(line, text, 10, color=text_colour)
    words.pack(side="left", fill="x")
    return words
