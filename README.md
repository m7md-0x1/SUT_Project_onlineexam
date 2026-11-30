# Online Examination System

CET111 applied project — Track 1, Python with a Tkinter interface.

## Run it

```
python main.py
```

Needs Python 3.8 or newer. Uses only the standard library — nothing to install.

## Demo accounts

| Role | User ID | Password |
|---|---|---|
| Instructor | `admin` | `admin123` |
| Student (no exams taken yet) | `s001` | `pass123` |
| Students with past results | `s002` – `s006` | `pass123` |

The login screen lists the first two — click one to fill in the boxes.

## Reset the data

```
python seed_data.py
```

Overwrites everything in `data/` with the sample questions, exams and results.
Run this before a demo so `s001` can take an exam fresh.

## Files

| File | Owner | What it does |
|---|---|---|
| `main.py` | M2 | Starts the program |
| `storage.py` | M1 | Loads and saves the JSON files, exports result slips |
| `validate.py` | M1 | Checks user input |
| `auth.py` | M2 | Login and user accounts |
| `questions.py` | M3 | Question bank |
| `seed_data.py` | M3 | Sample data |
| `exams.py` | M4 | Building exams |
| `reports.py` | M4 | Class statistics |
| `exam_run.py` | M5 | Running and marking an exam |
| `gui/theme.py` | M2 | Colours, fonts, icons |
| `gui/layout.py` | M2 | Sidebar and switching screens |
| `gui/widgets.py` | M1 | Buttons, fields, tables, dialogs |
| `gui/login_screen.py` | M2 | Sign-in |
| `gui/users_screen.py` | M2 | Manage users |
| `gui/question_bank_screen.py` | M3 | Manage questions |
| `gui/exams_screen.py` | M4 | Manage exams |
| `gui/reports_screen.py` | M4 | Overview and charts |
| `gui/student_home.py` | M5 | Student's exam list |
| `gui/exam_screen.py` | M5 | Taking an exam |
| `gui/result_screen.py` | M5 | Score and answer review |
| `gui/history_screen.py` | M1 | Student's past results |

Data lives in `data/*.json`. Exported result slips go to `exports/`.
