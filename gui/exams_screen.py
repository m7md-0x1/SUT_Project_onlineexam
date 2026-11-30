"""Exams screen: see every exam and build new ones.

Owner: Member 4
"""

import tkinter as tk

import exams
import questions
import reports
import storage
from gui import layout, theme, widgets

ANY_LEVEL = "Any difficulty"


def show(app):
    data = app["data"]
    actions, body = layout.page(app, "exams", "Exams",
                                f"{len(data['exams'])} exams  ·  built from the question bank",
                                scroll=True)
    widgets.button(actions, "New exam", lambda: open_builder(app), "primary", "add").pack(side="right")

    if len(data["exams"]) == 0:
        widgets.empty_state(body, "list", "No exams yet",
                            "Create one from the questions in your bank.").pack(fill="x")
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
    summary = reports.exam_summary(data["results"], exam["code"])
    outer, inner = widgets.card(parent, padding=20)

    top = tk.Frame(inner, bg=theme.SURFACE)
    top.pack(fill="x")
    widgets.chip(top, exam["code"], "accent").pack(side="left")
    widgets.label(top, exam["subject"], 9, color=theme.MUTED).pack(side="left", padx=(theme.px(10), 0))

    widgets.label(inner, exam["title"], 13, "semibold").pack(anchor="w", pady=(theme.px(14), theme.px(14)))

    stats = tk.Frame(inner, bg=theme.SURFACE)
    stats.pack(fill="x")
    figures = [("Questions", len(exam["question_ids"])),
               ("Marks", exams.total_marks(exam, data["questions"])),
               ("Minutes", exam["duration_min"]),
               ("Pass", f"{exam['pass_mark']}%")]
    for column, (title, value) in enumerate(figures):
        cell = tk.Frame(stats, bg=theme.SURFACE)
        cell.grid(row=0, column=column, sticky="w")
        stats.grid_columnconfigure(column, weight=1)
        widgets.label(cell, str(value), 14, "semibold").pack(anchor="w")
        widgets.label(cell, title, 8, color=theme.FAINT).pack(anchor="w")

    if summary["attempts"] > 0:
        widgets.label(inner, f"{summary['attempts']} attempts  ·  avg {summary['average']}%",
                      9, color=theme.MUTED).pack(anchor="w", pady=(theme.px(14), 0))
    else:
        widgets.label(inner, "Not taken yet", 9, color=theme.FAINT).pack(anchor="w", pady=(theme.px(14), 0))

    widgets.divider(inner, 12)
    footer = tk.Frame(inner, bg=theme.SURFACE)
    footer.pack(fill="x")
    if summary["attempts"] > 0:
        widgets.button(footer, "Report", lambda: layout.go(app, "reports", exam["code"]),
                       "ghost", "trend", size=9, padx=10, pady=5).pack(side="left")
    widgets.button(footer, "Delete", lambda: delete(app, exam), "ghost", "delete",
                   size=9, padx=10, pady=5).pack(side="right")
    return outer


def delete(app, exam):
    data = app["data"]
    taken = exams.count_attempts(data["results"], exam["code"])
    name = f"{exam['code']} · {exam['title']}"

    if taken == 0:
        ok = widgets.confirm(app, "Delete exam?", f"{name} will be removed. "
                             "The questions stay in the bank.", "Delete", "danger", "delete")
    else:
        students = "1 student has" if taken == 1 else f"{taken} students have"
        results = "result" if taken == 1 else "results"
        ok = widgets.confirm(app, "Delete a finished exam?",
                             f"{students} already taken {name}.\n\n"
                             f"Deleting it also permanently deletes their {taken} {results}: "
                             "they disappear from the students' history and from the reports. "
                             "The questions stay in the bank.\n\nThis cannot be undone.",
                             f"Delete exam and {taken} {results}", "danger", "warning")
    if not ok:
        return

    removed = exams.delete_exam(data["exams"], data["results"], exam["code"])
    storage.save("exams", data["exams"])
    if removed > 0:
        storage.save("results", data["results"])
        widgets.toast(app, f"{exam['code']} deleted with {removed} results")
    else:
        widgets.toast(app, f"{exam['code']} deleted")
    show(app)


def open_builder(app):
    """Pop-up for creating an exam, either from random or hand-picked questions."""
    data = app["data"]
    bank = data["questions"]
    subject_names = questions.subjects(bank)
    if len(subject_names) == 0:
        widgets.alert(app, "No questions", "Add questions to the bank before building an exam.", "warning")
        return

    top, body = widgets.dialog(app, "New exam", 680)
    widgets.dialog_header(body, "add", "New exam")

    title_frame, title_entry = widgets.field(body, "Exam title")
    title_frame.pack(fill="x", pady=(theme.px(8), 0))

    row = tk.Frame(body, bg=theme.SURFACE)
    row.pack(fill="x", pady=(theme.px(16), 0))
    subject_var = tk.StringVar(value=subject_names[0])
    subject_frame, _box = widgets.dropdown(row, "Subject", subject_names, subject_var, width=24,
                                           on_change=lambda _v: build_mode())
    subject_frame.pack(side="left", fill="x", expand=True)
    duration_frame, duration_entry = widgets.field(row, "Duration (minutes)", "10", width=8)
    duration_frame.pack(side="left", padx=(theme.px(14), 0))
    pass_frame, pass_entry = widgets.field(row, "Pass mark (%)", "60", width=8)
    pass_frame.pack(side="left", padx=(theme.px(14), 0))

    widgets.label(body, "Questions", 9, "semibold", theme.MUTED).pack(anchor="w", pady=(theme.px(16), theme.px(6)))
    mode_var = tk.StringVar(value="random")
    widgets.segmented(body, [("random", "Random from subject"), ("pick", "Choose questions")],
                      mode_var, lambda _v: build_mode()).pack(anchor="w")

    mode_frame = tk.Frame(body, bg=theme.SURFACE)
    mode_frame.pack(fill="x", pady=(theme.px(12), 0))
    state = {"picked": [], "count_entry": None, "level_var": tk.StringVar(value=ANY_LEVEL)}

    def build_mode():
        for child in mode_frame.winfo_children():
            child.destroy()
        state["picked"] = []
        pool = questions.search_questions(bank, subject=subject_var.get())

        if mode_var.get() == "random":
            line = tk.Frame(mode_frame, bg=theme.SURFACE)
            line.pack(fill="x")
            count_frame, state["count_entry"] = widgets.field(line, "How many", str(min(5, len(pool))), width=8)
            count_frame.pack(side="left")
            level_frame, _box = widgets.dropdown(line, "Difficulty", [ANY_LEVEL, "easy", "medium", "hard"],
                                                 state["level_var"], width=16)
            level_frame.pack(side="left", padx=(theme.px(14), 0))
            widgets.label(mode_frame, f"{len(pool)} questions available in {subject_var.get()}.",
                          9, color=theme.FAINT).pack(anchor="w", pady=(theme.px(10), 0))
            return

        table_frame, tree = widgets.table(mode_frame, [
            ("pick", "", 40, "center"), ("id", "ID", 64, "w"), ("level", "Level", 80, "w"),
            ("marks", "Marks", 60, "center"), ("text", "Question", 300, "w")], height=5)
        tree.configure(selectmode="none")
        table_frame.pack(fill="x")
        summary = widgets.label(mode_frame, "", 9, color=theme.MUTED)
        summary.pack(anchor="w", pady=(theme.px(8), 0))
        rows = []
        for q in pool:
            rows.append((q["id"], ("", q["id"], q["difficulty"].capitalize(), q["marks"], q["text"])))
        widgets.fill_table(tree, rows)

        def update_summary():
            marks = 0
            for question_id in state["picked"]:
                marks += questions.find_question(bank, question_id)["marks"]
            summary.configure(text=f"Selected {len(state['picked'])} questions  ·  {marks} marks"
                                   "  ·  click a row to add or remove it")

        def toggle(event):
            row_id = tree.identify_row(event.y)
            if not row_id:
                return
            if row_id in state["picked"]:
                state["picked"].remove(row_id)
                tree.set(row_id, "pick", "")
            else:
                state["picked"].append(row_id)
                tree.set(row_id, "pick", "✓")
            update_summary()

        tree.bind("<Button-1>", toggle)
        update_summary()

    build_mode()

    message = widgets.label(body, "", 9, color=theme.DANGER, wraplength=theme.px(620))
    message.pack(anchor="w", pady=(theme.px(12), 0))

    def create():
        try:
            if mode_var.get() == "random":
                level = state["level_var"].get()
                if level == ANY_LEVEL:
                    level = ""
                ids = exams.random_question_ids(bank, subject_var.get(), state["count_entry"].get(), level)
            else:
                ids = state["picked"]
            exam = exams.create_exam(data["exams"], bank, title_entry.get(), subject_var.get(),
                                     ids, duration_entry.get(), pass_entry.get())
        except ValueError as error:
            message.configure(text=str(error))
            return
        storage.save("exams", data["exams"])
        top.destroy()
        widgets.toast(app, f"{exam['code']} created with {len(ids)} questions")
        show(app)

    buttons = widgets.button_row(body)
    widgets.button(buttons, "Create exam", create, "primary", "check").pack(side="right")
    widgets.button(buttons, "Cancel", top.destroy, "secondary").pack(side="right", padx=(0, theme.px(10)))
    widgets.open_dialog(app, top)
    title_entry.focus_set()
