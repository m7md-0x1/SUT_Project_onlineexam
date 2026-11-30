"""Sample data so the program has something to show on first run.

Owner: Member 3

Run directly to RESET all data back to the samples:
    python seed_data.py
"""

import random

import exam_run
import exams as exam_builder
import storage

USERS = [
    {"user_id": "admin", "name": "Course Instructor", "password": "admin123", "role": "admin"},
    {"user_id": "s001", "name": "Sara Ahmed", "password": "pass123", "role": "student"},
    {"user_id": "s002", "name": "Omar Hassan", "password": "pass123", "role": "student"},
    {"user_id": "s003", "name": "Nour Khaled", "password": "pass123", "role": "student"},
    {"user_id": "s004", "name": "Youssef Adel", "password": "pass123", "role": "student"},
    {"user_id": "s005", "name": "Mariam Tarek", "password": "pass123", "role": "student"},
    {"user_id": "s006", "name": "Karim Fathy", "password": "pass123", "role": "student"},
]

TF = ["True", "False"]

# (subject, difficulty, type, text, options, answer_index, marks)
QUESTIONS = [
    ("Python Basics", "easy", "mcq", "What type does input() return by default?",
     ["String", "Integer", "Float", "Boolean"], 0, 2),
    ("Python Basics", "easy", "mcq", "Which operator gives the remainder of a division?",
     ["/", "//", "%", "**"], 2, 2),
    ("Python Basics", "medium", "mcq", "What is the output of print(7 // 2)?",
     ["3.5", "3", "4", "2"], 1, 3),
    ("Python Basics", "easy", "tf", "Python variable names are case-sensitive.",
     TF, 0, 1),
    ("Python Basics", "easy", "mcq", "Which call converts the string \"42\" to an integer?",
     ['str("42")', 'int("42")', 'float("42")', 'num("42")'], 1, 2),
    ("Python Basics", "easy", "mcq", "What does len(\"hello\") return?",
     ["4", "5", "6", "hello"], 1, 2),
    ("Python Basics", "medium", "tf", "The expression 3 == 3.0 evaluates to False.",
     TF, 1, 2),

    ("Control Flow", "medium", "mcq", "How many times does the body of  for i in range(2, 8, 2):  run?",
     ["3", "4", "6", "8"], 0, 3),
    ("Control Flow", "easy", "mcq", "Which keyword leaves a loop immediately?",
     ["continue", "pass", "break", "return"], 2, 2),
    ("Control Flow", "easy", "mcq", "Which keyword skips to the next loop iteration?",
     ["break", "continue", "pass", "skip"], 1, 2),
    ("Control Flow", "medium", "mcq",
     "x = 5.  if x > 3 and x < 5 prints A,  elif x == 5 prints B,  else prints C.  What is printed?",
     ["A", "B", "C", "Nothing"], 1, 3),
    ("Control Flow", "medium", "tf", "A while loop always runs its body at least once.",
     TF, 1, 2),
    ("Control Flow", "easy", "mcq", "Which numbers does range(5) produce?",
     ["1 to 5", "0 to 5", "0 to 4", "1 to 4"], 2, 2),

    ("Data Structures", "easy", "mcq", "Which data type stores key-value pairs?",
     ["list", "tuple", "set", "dictionary"], 3, 2),
    ("Data Structures", "medium", "mcq", "Which of these cannot be changed after it is created?",
     ["list", "dictionary", "tuple", "set"], 2, 3),
    ("Data Structures", "medium", "mcq", "What does [1, 2, 3][-1] return?",
     ["1", "3", "-1", "An error"], 1, 3),
    ("Data Structures", "medium", "mcq", "What happens when you add a value that is already in a set?",
     ["It is stored twice", "It raises an error", "Nothing - it is ignored", "It replaces the old one"], 2, 3),
    ("Data Structures", "easy", "mcq", "Which method adds one item to the end of a list?",
     ["add()", "append()", "push()", "put()"], 1, 2),
    ("Data Structures", "easy", "tf", "Dictionary keys must be unique.",
     TF, 0, 1),
    ("Data Structures", "hard", "mcq", 'What is len({"a": 1, "b": 2})?',
     ["1", "2", "3", "4"], 1, 3),

    ("Files & JSON", "easy", "mcq", "Which module reads and writes JSON in Python?",
     ["csv", "json", "os", "pickle"], 1, 2),
    ("Files & JSON", "medium", "mcq", "Which open() mode replaces the whole file?",
     ['"r"', '"a"', '"w"', '"x"'], 2, 3),
    ("Files & JSON", "medium", "mcq", "A file contains a JSON array. What does json.load() return?",
     ["A string", "A list", "A tuple", "A set"], 1, 3),
    ("Files & JSON", "easy", "tf", "A  with open(...)  block closes the file automatically.",
     TF, 0, 2),

    ("Computer Fundamentals", "easy", "mcq", "Which component executes program instructions?",
     ["RAM", "CPU", "Hard disk", "Monitor"], 1, 2),
    ("Computer Fundamentals", "easy", "mcq", "How many bits are in one byte?",
     ["4", "8", "16", "32"], 1, 1),
    ("Computer Fundamentals", "medium", "mcq", "What is the binary number 1010 in decimal?",
     ["8", "10", "12", "5"], 1, 3),
    ("Computer Fundamentals", "easy", "mcq", "Which memory loses its contents when the power is off?",
     ["ROM", "Hard disk", "RAM", "SSD"], 2, 2),
    ("Computer Fundamentals", "hard", "tf", "An interpreter translates and runs a program one statement at a time.",
     TF, 0, 2),
    ("Computer Fundamentals", "easy", "mcq", "Which of these is an input device?",
     ["Printer", "Speaker", "Keyboard", "Monitor"], 2, 1),
]

EXAMS = [
    {"code": "EX001", "title": "Python Basics Quiz", "subject": "Python Basics",
     "duration_min": 10, "question_ids": ["Q001", "Q002", "Q003", "Q004", "Q005", "Q006", "Q007"],
     "pass_mark": 60},
    {"code": "EX002", "title": "Data Structures Test", "subject": "Data Structures",
     "duration_min": 12, "question_ids": ["Q014", "Q015", "Q016", "Q017", "Q018", "Q019", "Q020"],
     "pass_mark": 50},
    {"code": "EX003", "title": "Computer Fundamentals", "subject": "Computer Fundamentals",
     "duration_min": 8, "question_ids": ["Q025", "Q026", "Q027", "Q028", "Q029", "Q030"],
     "pass_mark": 60},
]

# (student, exam, skill 0-1, date) - s001 is left with no attempts for the live demo
SAMPLE_ATTEMPTS = [
    ("s002", "EX001", 0.90, "2026-10-12 10:05"), ("s003", "EX001", 0.70, "2026-10-12 10:07"),
    ("s004", "EX001", 0.45, "2026-10-12 10:11"), ("s005", "EX001", 0.80, "2026-10-12 10:14"),
    ("s006", "EX001", 0.55, "2026-10-12 10:20"),
    ("s002", "EX002", 0.75, "2026-10-15 12:30"), ("s003", "EX002", 0.60, "2026-10-15 12:33"),
    ("s004", "EX002", 0.40, "2026-10-15 12:41"), ("s005", "EX002", 0.85, "2026-10-15 12:44"),
    ("s003", "EX003", 0.80, "2026-10-18 09:02"), ("s006", "EX003", 0.50, "2026-10-18 09:15"),
]

DIFFICULTY_FACTOR = {"easy": 1.0, "medium": 0.75, "hard": 0.55}


def build_questions():
    questions = []
    for number, row in enumerate(QUESTIONS, 1):
        subject, difficulty, question_type, text, options, answer_index, marks = row
        questions.append({
            "id": "Q" + str(number).zfill(3),
            "subject": subject,
            "difficulty": difficulty,
            "type": question_type,
            "text": text,
            "options": list(options),
            "answer_index": answer_index,
            "marks": marks,
        })
    return questions


def build_results(questions):
    """Simulated attempts, marked by the real marking function so the
    stored scores always agree with the stored answers."""
    rng = random.Random(2026)
    results = []
    for student_id, code, skill, timestamp in SAMPLE_ATTEMPTS:
        exam = exam_builder.find_exam(EXAMS, code)
        exam_qs = exam_builder.exam_questions(exam, questions)
        answers = []
        for question in exam_qs:
            chance = skill * DIFFICULTY_FACTOR[question["difficulty"]]
            if rng.random() < chance:
                answers.append(question["answer_index"])
            elif rng.random() < 0.15:
                answers.append(None)
            else:
                wrong = [i for i in range(len(question["options"])) if i != question["answer_index"]]
                answers.append(rng.choice(wrong))

        score, total, percent, status, _review = exam_run.mark(exam, exam_qs, answers)
        results.append({
            "student_id": student_id,
            "exam_code": code,
            "answers": answers,
            "score": score,
            "total": total,
            "percent": percent,
            "status": status,
            "time_taken_sec": rng.randint(150, exam["duration_min"] * 60 - 30),
            "timestamp": timestamp,
        })
    return results


def reset():
    """Overwrite all four data files with the sample data."""
    questions = build_questions()
    storage.save("users", USERS)
    storage.save("questions", questions)
    storage.save("exams", EXAMS)
    storage.save("results", build_results(questions))


def ensure_data():
    """On first run (no users yet) fill the data files with samples."""
    if len(storage.load("users")) == 0:
        reset()


if __name__ == "__main__":
    reset()
    print("Sample data written to", storage.DATA_DIR)
