"""Users screen: list accounts, add new ones, remove old ones.

Owner: Member 2
"""

import tkinter as tk

import auth
import storage
from gui import layout, theme, widgets

ROLE_NAMES = {"admin": "Instructor", "student": "Student"}


def show(app):
    data = app["data"]
    users = data["users"]
    students = len([user for user in users if user["role"] == "student"])
    actions, body = layout.page(app, "users", "Users",
                                f"{students} students  ·  {len(users) - students} instructors")

    body.grid_columnconfigure(0, weight=1)
    body.grid_rowconfigure(0, weight=1)

    # ----- left: table of accounts
    left = tk.Frame(body, bg=theme.BG)
    left.grid(row=0, column=0, sticky="nsew")
    table_frame, tree = widgets.table(left, [
        ("id", "User ID", 100, "w"), ("role", "Role", 110, "w"),
        ("taken", "Exams taken", 110, "center"), ("name", "Name", 220, "w")], height=12)
    table_frame.pack(fill="both", expand=True)

    rows = []
    for user in users:
        taken = len([a for a in data["results"] if a["student_id"] == user["user_id"]])
        rows.append((user["user_id"], (user["user_id"], ROLE_NAMES[user["role"]],
                                       taken if user["role"] == "student" else "—", user["name"])))
    widgets.fill_table(tree, rows)

    below = tk.Frame(left, bg=theme.BG)
    below.pack(fill="x", pady=(theme.px(12), 0))
    widgets.label(below, "Select a user to remove them.", 9, color=theme.FAINT).pack(side="left")

    def remove_selected():
        chosen = tree.selection()
        if not chosen:
            return
        user_id = chosen[0]
        if not widgets.confirm(app, "Remove user?", f"The account '{user_id}' will be deleted. "
                               "Their past results are kept in the reports.", "Remove", "danger", "delete"):
            return
        try:
            auth.remove_user(users, user_id, app["user"]["user_id"])
        except ValueError as error:
            widgets.alert(app, "Cannot remove", str(error), "warning")
            return
        storage.save("users", users)
        widgets.toast(app, f"{user_id} removed")
        show(app)

    remove_button = widgets.button(below, "Remove", remove_selected, "danger", "delete")
    remove_button.pack(side="right")
    widgets.set_enabled(remove_button, False)
    tree.bind("<<TreeviewSelect>>", lambda _e: widgets.set_enabled(remove_button, bool(tree.selection())))

    # ----- right: add-user form
    form_card, form = widgets.card(body, padding=22)
    form_card.grid(row=0, column=1, sticky="n", padx=(theme.px(20), 0))
    form.configure(width=theme.px(300))
    widgets.label(form, "Add a user", 13, "semibold").pack(anchor="w")
    widgets.label(form, "Students can sit exams; instructors manage them.", 9,
                  color=theme.MUTED, wraplength=theme.px(290)).pack(anchor="w", pady=(theme.px(2), theme.px(16)))

    id_frame, id_entry = widgets.field(form, "User ID", width=28)
    id_frame.pack(fill="x")
    name_frame, name_entry = widgets.field(form, "Full name")
    name_frame.pack(fill="x", pady=(theme.px(14), 0))
    pw_frame, pw_entry = widgets.field(form, "Password", show="•")
    pw_frame.pack(fill="x", pady=(theme.px(14), 0))

    widgets.label(form, "Role", 9, "semibold", theme.MUTED).pack(anchor="w", pady=(theme.px(14), theme.px(6)))
    role_var = tk.StringVar(value="student")
    widgets.segmented(form, [("student", "Student"), ("admin", "Instructor")], role_var).pack(anchor="w")

    message = widgets.label(form, "", 9, color=theme.DANGER, wraplength=theme.px(290))
    message.pack(anchor="w", fill="x", pady=(theme.px(12), theme.px(4)))

    def add():
        try:
            user = auth.add_user(users, id_entry.get(), name_entry.get(), pw_entry.get(), role_var.get())
        except ValueError as error:
            message.configure(text=str(error))
            return
        storage.save("users", users)
        widgets.toast(app, f"{user['name']} added")
        show(app)

    widgets.button(form, "Add user", add, "primary", "add").pack(fill="x")
