"""Question bank screen: browse, search, add, edit and delete questions.

Owner: Member 3
"""

import tkinter as tk

import questions
import storage
from gui import layout, theme, widgets

ALL_SUBJECTS = "All subjects"
TYPE_NAMES = {"mcq": "Multiple choice", "tf": "True / False"}


def show(app):
    bank = app["data"]["questions"]
    subject_names = questions.subjects(bank)
    actions, body = layout.page(app, "questions", "Question bank",
                                f"{len(bank)} questions across {len(subject_names)} subjects")
    widgets.button(actions, "New question", lambda: open_editor(app, None),
                   "primary", "add").pack(side="right")

    # ----- toolbar: search, subject, difficulty, edit/delete
    toolbar = tk.Frame(body, bg=theme.BG)
    toolbar.pack(fill="x", pady=(0, theme.px(14)))

    search_frame, search = widgets.field(toolbar, None, icon_name="search", width=26)
    search_frame.pack(side="left")
    subject_var = tk.StringVar(value=ALL_SUBJECTS)
    subject_frame, _box = widgets.dropdown(toolbar, None, [ALL_SUBJECTS] + subject_names,
                                           subject_var, width=20, on_change=lambda _v: refresh())
    subject_frame.pack(side="left", padx=(theme.px(12), 0))
    level_var = tk.StringVar(value="")
    widgets.segmented(toolbar, [("", "All"), ("easy", "Easy"), ("medium", "Medium"), ("hard", "Hard")],
                      level_var, lambda _v: refresh()).pack(side="left", padx=(theme.px(12), 0))

    delete_button = widgets.button(toolbar, "Delete", lambda: delete_selected(), "danger", "delete")
    delete_button.pack(side="right")
    edit_button = widgets.button(toolbar, "Edit", lambda: edit_selected(), "secondary", "edit")
    edit_button.pack(side="right", padx=(0, theme.px(10)))

    # ----- table
    table_frame, tree = widgets.table(body, [
        ("id", "ID", 70, "w"), ("subject", "Subject", 170, "w"), ("level", "Level", 90, "w"),
        ("type", "Type", 130, "w"), ("marks", "Marks", 70, "center"), ("text", "Question", 320, "w"),
    ], height=12)
    table_frame.pack(fill="both", expand=True)
    count = widgets.label(body, "", 9, color=theme.FAINT)
    count.pack(anchor="w", pady=(theme.px(10), 0))

    def selected_id():
        chosen = tree.selection()
        return chosen[0] if chosen else None

    def update_buttons():
        has_selection = selected_id() is not None
        widgets.set_enabled(edit_button, has_selection)
        widgets.set_enabled(delete_button, has_selection)

    def refresh():
        subject = subject_var.get()
        if subject == ALL_SUBJECTS:
            subject = ""
        found = questions.search_questions(bank, search.get(), subject, level_var.get())
        rows = []
        for q in found:
            rows.append((q["id"], (q["id"], q["subject"], q["difficulty"].capitalize(),
                                   TYPE_NAMES[q["type"]], q["marks"], q["text"])))
        widgets.fill_table(tree, rows)
        count.configure(text=f"Showing {len(found)} of {len(bank)} questions  ·  "
                             "double-click a row to edit it")
        update_buttons()

    def edit_selected():
        question_id = selected_id()
        if question_id is None:
            return
        try:
            questions.check_editable(app["data"]["exams"], app["data"]["results"], question_id)
        except ValueError as error:
            widgets.alert(app, "Cannot edit", str(error), "warning")
            return
        open_editor(app, questions.find_question(bank, question_id))

    def delete_selected():
        question_id = selected_id()
        if question_id is None:
            return
        if not widgets.confirm(app, "Delete question?",
                               f"{question_id} will be removed from the question bank. "
                               "This cannot be undone.", "Delete", "danger", "delete"):
            return
        try:
            questions.delete_question(bank, app["data"]["exams"], question_id)
        except ValueError as error:
            widgets.alert(app, "Cannot delete", str(error), "warning")
            return
        storage.save("questions", bank)
        widgets.toast(app, f"{question_id} deleted")
        show(app)

    search.bind("<KeyRelease>", lambda _e: refresh())
    tree.bind("<<TreeviewSelect>>", lambda _e: update_buttons())
    tree.bind("<Double-1>", lambda _e: edit_selected())
    tree.bind("<Delete>", lambda _e: delete_selected())
    refresh()


def open_editor(app, question):
    """The add/edit pop-up. question=None means a new question."""
    bank = app["data"]["questions"]
    is_new = question is None
    if is_new:
        question = {"subject": "", "difficulty": "easy", "type": "mcq", "text": "",
                    "options": ["", "", "", ""], "answer_index": None, "marks": 2}

    top, body = widgets.dialog(app, "New question" if is_new else "Edit question", 620)
    widgets.dialog_header(body, "add" if is_new else "edit",
                          "New question" if is_new else f"Edit {question['id']}")

    # subject + marks
    row = tk.Frame(body, bg=theme.SURFACE)
    row.pack(fill="x", pady=(theme.px(8), 0))
    subject_var = tk.StringVar(value=question["subject"])
    subject_frame, _box = widgets.dropdown(row, "Subject (pick or type a new one)",
                                           questions.subjects(bank), subject_var,
                                           width=30, editable=True)
    subject_frame.pack(side="left", fill="x", expand=True)
    marks_frame, marks_entry = widgets.field(row, "Marks", str(question["marks"]), width=6)
    marks_frame.pack(side="left", padx=(theme.px(14), 0))

    # difficulty + type
    row = tk.Frame(body, bg=theme.SURFACE)
    row.pack(fill="x", pady=(theme.px(16), 0))
    level_var = tk.StringVar(value=question["difficulty"])
    type_var = tk.StringVar(value=question["type"])
    level_box = tk.Frame(row, bg=theme.SURFACE)
    level_box.pack(side="left")
    widgets.label(level_box, "Difficulty", 9, "semibold", theme.MUTED).pack(anchor="w", pady=(0, theme.px(6)))
    widgets.segmented(level_box, [("easy", "Easy"), ("medium", "Medium"), ("hard", "Hard")],
                      level_var).pack(anchor="w")
    type_box = tk.Frame(row, bg=theme.SURFACE)
    type_box.pack(side="left", padx=(theme.px(24), 0))
    widgets.label(type_box, "Type", 9, "semibold", theme.MUTED).pack(anchor="w", pady=(0, theme.px(6)))
    widgets.segmented(type_box, [("mcq", "Multiple choice"), ("tf", "True / False")],
                      type_var, lambda _v: build_options()).pack(anchor="w")

    text_frame, text_box = widgets.text_area(body, "Question", question["text"], height=3)
    text_frame.pack(fill="x", pady=(theme.px(16), 0))

    # answer options
    widgets.label(body, "Answer options  ·  click a letter to mark the correct answer", 9,
                  "semibold", theme.MUTED).pack(anchor="w", pady=(theme.px(16), theme.px(6)))
    options_frame = tk.Frame(body, bg=theme.SURFACE)
    options_frame.pack(fill="x")

    mcq_texts = list(question["options"]) if question["type"] == "mcq" else ["", "", "", ""]
    while len(mcq_texts) < 4:
        mcq_texts.append("")
    state = {"correct": question["answer_index"], "entries": [], "badges": []}

    def paint_badges():
        for position, (badge, letter) in enumerate(state["badges"]):
            correct = position == state["correct"]
            badge.configure(bg="#059669" if correct else theme.SURFACE_3)
            letter.configure(bg="#059669" if correct else theme.SURFACE_3,
                             fg="#ffffff" if correct else theme.MUTED,
                             text=theme.icon("check") if correct else "ABCDEF"[position],
                             font=theme.icon_font(10) if correct else theme.font(9, "bold"))

    def mark_correct(position):
        state["correct"] = position
        paint_badges()

    def build_options():
        # remember what was typed before rebuilding
        for position, entry in enumerate(state["entries"]):
            mcq_texts[position] = entry.get()
        for child in options_frame.winfo_children():
            child.destroy()
        state["entries"], state["badges"] = [], []
        if state["correct"] is not None and state["correct"] >= (len(mcq_texts) if type_var.get() == "mcq" else 2):
            state["correct"] = None

        if type_var.get() == "mcq":
            texts = mcq_texts
        else:
            texts = questions.TRUE_FALSE_OPTIONS
        for position, value in enumerate(texts):
            line = tk.Frame(options_frame, bg=theme.SURFACE)
            line.pack(fill="x", pady=theme.px(3))
            badge = tk.Frame(line, width=theme.px(34), height=theme.px(34), cursor="hand2")
            badge.pack_propagate(False)
            badge.pack(side="left", padx=(0, theme.px(10)))
            letter = tk.Label(badge, cursor="hand2")
            letter.pack(expand=True)
            for part in (badge, letter):
                part.bind("<Button-1>", lambda _e, p=position: mark_correct(p))
            state["badges"].append((badge, letter))

            if type_var.get() == "mcq":
                entry_frame, entry = widgets.field(line, None, value)
                entry_frame.pack(side="left", fill="x", expand=True)
                state["entries"].append(entry)
            else:
                widgets.label(line, value, 11).pack(side="left")
        paint_badges()

    build_options()

    message = widgets.label(body, "", 9, color=theme.DANGER, wraplength=theme.px(560))
    message.pack(anchor="w", pady=(theme.px(12), 0))

    def save():
        options = [entry.get() for entry in state["entries"]]
        fields = (subject_var.get(), level_var.get(), type_var.get(),
                  text_box.get("1.0", "end"), options, state["correct"], marks_entry.get())
        try:
            if is_new:
                saved = questions.add_question(bank, *fields)
            else:
                saved = questions.update_question(bank, question["id"], *fields)
        except ValueError as error:
            message.configure(text=str(error))
            return
        storage.save("questions", bank)
        top.destroy()
        widgets.toast(app, f"{saved['id']} saved")
        show(app)

    buttons = widgets.button_row(body)
    widgets.button(buttons, "Save question", save, "primary", "save").pack(side="right")
    widgets.button(buttons, "Cancel", top.destroy, "secondary").pack(side="right", padx=(0, theme.px(10)))
    widgets.open_dialog(app, top)
    text_box.focus_set()
