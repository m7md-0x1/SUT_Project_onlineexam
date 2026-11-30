"""Overview and reports: headline numbers, score distribution, weak questions.

Owner: Member 4

The exam report widgets are built once. Choosing another exam only changes
their numbers, bars and table rows - nothing is destroyed and rebuilt, which
keeps switching between exams instant.
"""

import tkinter as tk

import auth
import exams
import reports
from gui import layout, theme, widgets

MISSED_ROWS = 5


def show(app, code=None):
    data = app["data"]
    actions, body = layout.page(app, "reports", "Overview",
                                "How your students are performing", scroll=True)

    numbers = reports.overall_numbers(data)
    widgets.tile_row(body, [
        ("Questions", numbers["questions"], "in the bank", theme.TEXT),
        ("Exams", numbers["exams"], "ready to take", theme.TEXT),
        ("Students", numbers["students"], "registered", theme.TEXT),
        ("Attempts", numbers["attempts"], "exams submitted", theme.TEXT),
        ("Average score", f"{numbers['average']}%", "across all exams", theme.ACCENT_TEXT),
    ]).pack(fill="x")

    if len(data["exams"]) == 0:
        widgets.empty_state(body, "report", "No exams yet",
                            "Reports appear once an exam has been taken.").pack(fill="x")
        return

    # choose which exam to report on
    labels = {}
    for exam in data["exams"]:
        labels[f"{exam['code']}  ·  {exam['title']}"] = exam["code"]
    if code is None:
        code = data["exams"][0]["code"]
        for exam in data["exams"]:
            if reports.exam_summary(data["results"], exam["code"])["attempts"] > 0:
                code = exam["code"]
                break
    exam = exams.find_exam(data["exams"], code)

    heading = tk.Frame(body, bg=theme.BG)
    heading.pack(fill="x", pady=(theme.px(34), theme.px(14)))
    widgets.label(heading, "Exam report", 14, "semibold").pack(side="left", anchor="s")
    chosen = tk.StringVar(value=f"{exam['code']}  ·  {exam['title']}")

    update_report = build_report(app, body)

    def on_pick(value):
        box.selection_clear()
        # wait a moment so the drop-down list closes before the numbers change
        app["root"].after(15, lambda: update_report(labels[value]))

    picker, box = widgets.dropdown(heading, None, list(labels), chosen, width=34, on_change=on_pick)
    picker.pack(side="right")
    update_report(code)


def build_report(app, parent):
    """Create the report widgets (empty) and return update(code), which
    fills them in for one exam."""
    data = app["data"]
    holder = tk.Frame(parent, bg=theme.BG)
    holder.pack(fill="x")

    empty = widgets.empty_state(holder, "report", "Nobody has taken this exam yet",
                                "Its report will appear after the first attempt.")
    content = tk.Frame(holder, bg=theme.BG)

    tiles = widgets.tile_row(content, [
        ("Attempts", "", " ", theme.TEXT),
        ("Average", "", "", theme.ACCENT_TEXT),
        ("Highest", "", "", theme.SUCCESS),
        ("Lowest", "", "", theme.DANGER),
        ("Pass rate", "", " ", theme.TEXT),
    ])
    tiles.pack(fill="x")

    charts = tk.Frame(content, bg=theme.BG)
    charts.pack(fill="x", pady=(theme.px(16), 0))
    charts.grid_columnconfigure(0, weight=1, uniform="charts")
    charts.grid_columnconfigure(1, weight=1, uniform="charts")

    left, inner = widgets.card(charts)
    left.grid(row=0, column=0, sticky="nsew", padx=(0, theme.px(8)))
    widgets.label(inner, "Score distribution", 12, "semibold").pack(anchor="w")
    widgets.label(inner, "Number of students in each score band", 9,
                  color=theme.MUTED).pack(anchor="w", pady=(0, theme.px(12)))
    set_chart = distribution_chart(inner)

    right, inner = widgets.card(charts)
    right.grid(row=0, column=1, sticky="nsew", padx=(theme.px(8), 0))
    widgets.label(inner, "Most missed questions", 12, "semibold").pack(anchor="w")
    widgets.label(inner, "Share of students who got each one wrong", 9,
                  color=theme.MUTED).pack(anchor="w", pady=(0, theme.px(12)))
    missed = [missed_question_row(inner) for _ in range(MISSED_ROWS)]

    heading = tk.Frame(content, bg=theme.BG)
    heading.pack(fill="x", pady=(theme.px(28), theme.px(12)))
    widgets.label(heading, "Attempts", 14, "semibold").pack(side="left")
    widgets.label(heading, "Double-click a row to see that student's answers", 9,
                  color=theme.FAINT).pack(side="right", anchor="s")
    table_frame, tree = widgets.table(content, [
        ("student", "Student", 200, "w"), ("id", "ID", 80, "w"), ("score", "Score", 90, "center"),
        ("percent", "Percent", 90, "center"), ("result", "Result", 90, "center"),
        ("date", "Submitted", 160, "w")], height=6)  # fixed: resizing it makes switching slow
    table_frame.pack(fill="x")

    state = {"attempts": []}

    def open_attempt(_event):
        chosen = tree.selection()
        if chosen:
            layout.go(app, "result", state["attempts"][int(chosen[0])], "reports")

    tree.bind("<Double-1>", open_attempt)

    def update(code):
        exam = exams.find_exam(data["exams"], code)
        summary = reports.exam_summary(data["results"], code)
        if summary["attempts"] == 0:
            content.pack_forget()
            empty.pack(fill="x")
            return
        empty.pack_forget()
        content.pack(fill="x")

        rate_colour = theme.SUCCESS if summary["pass_rate"] >= 50 else theme.DANGER
        widgets.set_tile(tiles.tiles[0], summary["attempts"], f"pass mark {exam['pass_mark']}%")
        widgets.set_tile(tiles.tiles[1], f"{summary['average']}%")
        widgets.set_tile(tiles.tiles[2], f"{summary['highest']}%")
        widgets.set_tile(tiles.tiles[3], f"{summary['lowest']}%")
        widgets.set_tile(tiles.tiles[4], f"{summary['pass_rate']}%", f"{summary['passed']} passed", rate_colour)

        set_chart(reports.score_distribution(data["results"], code), exam["pass_mark"])

        weak = reports.weak_questions(exam, data["questions"], data["results"], MISSED_ROWS)
        for row, set_row in missed:
            row.pack_forget()
        for (row, set_row), (question, _wrong, _total, percent) in zip(missed, weak):
            set_row(question, percent)
            row.pack(fill="x", pady=(0, theme.px(12)))

        attempts = sorted(reports.attempts_for_exam(data["results"], code),
                          key=lambda attempt: attempt["percent"], reverse=True)
        state["attempts"] = attempts
        rows = []
        for number, attempt in enumerate(attempts):
            student = auth.get_user(data["users"], attempt["student_id"])
            name = student["name"] if student else "(removed user)"
            rows.append((str(number), (name, attempt["student_id"],
                                       f"{attempt['score']} / {attempt['total']}",
                                       f"{attempt['percent']}%", attempt["status"], attempt["timestamp"])))
        widgets.fill_table(tree, rows)

    return update


def distribution_chart(parent):
    """Ten vertical bars, one per 10% band. Bands at or above the pass mark
    are drawn in the accent colour. Returns set_data(bands, pass_mark)."""
    canvas = tk.Canvas(parent, height=theme.px(210), bg=theme.SURFACE, highlightthickness=0, bd=0)
    canvas.pack(fill="x")
    legend = tk.Frame(parent, bg=theme.SURFACE)
    legend.pack(anchor="w", pady=(theme.px(10), 0))
    for colour, text in ((theme.ACCENT, "At or above pass mark"), (theme.BORDER_STRONG, "Below pass mark")):
        tk.Frame(legend, bg=colour, width=theme.px(10), height=theme.px(10)).pack(side="left")
        widgets.label(legend, text, 8, color=theme.MUTED).pack(side="left", padx=(theme.px(6), theme.px(16)))

    state = {"bands": [0] * 10, "pass_mark": 50}

    def draw(_event=None):
        canvas.delete("all")
        px = theme.px
        bands = state["bands"]
        width, height = canvas.winfo_width(), canvas.winfo_height()
        bottom = height - px(22)
        top = px(18)
        highest = max(max(bands), 1)
        slot = width / len(bands)
        bar_width = slot * 0.62
        canvas.create_rectangle(0, bottom, width, bottom + 1, fill=theme.BORDER, width=0)
        for band, count in enumerate(bands):
            x0 = slot * band + (slot - bar_width) / 2
            colour = theme.ACCENT if band * 10 >= state["pass_mark"] else theme.BORDER_STRONG
            if count > 0:
                bar_top = bottom - (bottom - top) * count / highest
                canvas.create_rectangle(x0, bar_top, x0 + bar_width, bottom, fill=colour, width=0)
                canvas.create_text(x0 + bar_width / 2, bar_top - px(9), text=str(count),
                                   font=theme.font(8, "semibold"), fill=theme.TEXT)
            canvas.create_text(x0 + bar_width / 2, bottom + px(11), text=f"{band * 10}",
                               font=theme.font(8), fill=theme.FAINT)

    def set_data(bands, pass_mark):
        state["bands"] = bands
        state["pass_mark"] = pass_mark
        draw()

    canvas.bind("<Configure>", draw)
    return set_data


def missed_question_row(parent):
    """One row of the 'most missed' list. Returns (row, set_row)."""
    row = tk.Frame(parent, bg=theme.SURFACE)
    top = tk.Frame(row, bg=theme.SURFACE)
    top.pack(fill="x")
    chip = widgets.chip(top, "", "neutral")
    chip.pack(side="left")
    percent_label = widgets.label(top, "", 10, "semibold")
    percent_label.pack(side="right")
    text_label = widgets.label(top, "", 9)
    text_label.pack(side="left", padx=(theme.px(10), 0))
    bar = widgets.progress_bar(row, 0, theme.WARNING, height=6)
    bar.pack(fill="x", pady=(theme.px(6), 0))

    def set_row(question, percent):
        colour = theme.DANGER if percent >= 50 else theme.WARNING
        text = question["text"] if len(question["text"]) <= 52 else question["text"][:50] + "…"
        chip.configure(text=question["id"])
        text_label.configure(text=text)
        percent_label.configure(text=f"{percent}%", fg=colour)
        bar.set_fraction(percent / 100, colour)

    return row, set_row
