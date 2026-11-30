"""Reading and writing the program's data files.

Owner: Member 1

Every list of records (users, questions, exams, results) lives in its own
JSON file inside the data/ folder. The rest of the program never opens a
file directly - it calls load() and save() from here.
"""

import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
EXPORT_DIR = os.path.join(BASE_DIR, "exports")

FILE_NAMES = ("users", "questions", "exams", "results")


def file_path(name):
    """Return the full path of a data file, e.g. file_path("users")."""
    return os.path.join(DATA_DIR, name + ".json")


def load(name):
    """Load a list of records. A missing file is created as an empty list."""
    path = file_path(name)
    if not os.path.exists(path):
        save(name, [])
        return []
    with open(path, encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            raise ValueError(f"{name}.json is damaged and could not be read.")


def save(name, records):
    """Write a list of records back to its JSON file."""
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(file_path(name), "w", encoding="utf-8") as file:
        json.dump(records, file, indent=2, ensure_ascii=False)


def load_all():
    """Load every data file into one dictionary keyed by file name."""
    data = {}
    for name in FILE_NAMES:
        data[name] = load(name)
    return data


def next_id(records, key, prefix, width=3):
    """Generate the next ID in a series, e.g. Q007 -> Q008."""
    highest = 0
    for record in records:
        value = record[key]
        number_part = value[len(prefix):]
        if value.startswith(prefix) and number_part.isdigit():
            highest = max(highest, int(number_part))
    return prefix + str(highest + 1).zfill(width)


def export_result_slip(attempt, exam, student_name, review):
    """Write a plain-text result slip and return the path of the new file."""
    os.makedirs(EXPORT_DIR, exist_ok=True)
    file_name = f"slip_{attempt['student_id']}_{attempt['exam_code']}.txt"
    path = os.path.join(EXPORT_DIR, file_name)

    line = "=" * 56
    lines = [
        line,
        "ONLINE EXAMINATION SYSTEM - RESULT SLIP".center(56),
        line,
        f"Student : {student_name} ({attempt['student_id']})",
        f"Exam    : {exam['title']} ({exam['code']})",
        f"Subject : {exam['subject']}",
        f"Date    : {attempt['timestamp']}",
        "-" * 56,
        f"Score   : {attempt['score']} / {attempt['total']}",
        f"Percent : {attempt['percent']}%   (pass mark {exam['pass_mark']}%)",
        f"Result  : {attempt['status']}",
        "-" * 56,
        "Question review:",
    ]
    for number, item in enumerate(review, 1):
        mark = "correct" if item["correct"] else "wrong"
        if item["chosen_text"] is None:
            mark = "not answered"
        lines.append(f"  {number:>2}. {item['earned']}/{item['marks']} marks - {mark}")
    lines.append(line)

    with open(path, "w", encoding="utf-8") as file:
        file.write("\n".join(lines) + "\n")
    return path
