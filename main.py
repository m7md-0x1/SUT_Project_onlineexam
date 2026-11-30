"""Online Examination System - start the program here.

    python main.py

Owner: Member 2

`app` is one dictionary shared by every screen:
    app["root"]    the main window
    app["data"]    the four lists loaded from the JSON files
    app["user"]    the signed-in user record (None when signed out)
    app["routes"]  screen name -> the function that draws that screen
"""

import tkinter as tk

import seed_data
import storage
from gui import (exam_screen, exams_screen, history_screen, layout, login_screen,
                 question_bank_screen, reports_screen, result_screen, student_home,
                 theme, users_screen, widgets)


def main():
    theme.enable_dpi_awareness()
    root = tk.Tk()
    root.title("Online Examination System")
    theme.setup(root)
    theme.place_window(root, 1280, 800, 1080, 700)
    widgets.install_mousewheel(root)

    app = {"root": root, "data": None, "user": None, "routes": {
        "login": login_screen.show,
        "reports": reports_screen.show,
        "questions": question_bank_screen.show,
        "exams": exams_screen.show,
        "users": users_screen.show,
        "student_home": student_home.show,
        "history": history_screen.show,
        "exam": exam_screen.show,
        "result": result_screen.show,
    }}

    # main algorithm step 2: load users, questions, exams and results
    try:
        seed_data.ensure_data()
        app["data"] = storage.load_all()
    except ValueError as error:
        widgets.alert(app, "Data file problem", f"{error}\n\nRun  python seed_data.py  to "
                      "restore the sample data.", "error")
        root.destroy()
        return

    layout.go(app, "login")
    theme.dark_title_bar(root)
    root.mainloop()


if __name__ == "__main__":
    main()
