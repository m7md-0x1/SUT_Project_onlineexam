"""The question bank: add, search, update and delete questions.

Owner: Member 3

A question record looks like this:

    {
        "id": "Q001",
        "subject": "Python Basics",
        "difficulty": "easy",
        "type": "mcq",
        "text": "What type does input() return by default?",
        "options": ["String", "Integer", "Float", "Boolean"],
        "answer_index": 0,
        "marks": 2
    }

The correct answer is stored as a POSITION in the options list, so the
correct option can appear anywhere - and can be shuffled during the exam.
"""

import storage
import validate

DIFFICULTIES = ("easy", "medium", "hard")
TYPES = ("mcq", "tf")
TRUE_FALSE_OPTIONS = ["True", "False"]


def check_question(subject, difficulty, question_type, text, options, answer_index, marks):
    """Validate every field and return a clean dictionary (without an ID)."""
    subject = validate.require_text(subject, "Subject")
    text = validate.require_text(text, "Question text")
    difficulty = validate.require_choice(difficulty, DIFFICULTIES, "Difficulty")
    question_type = validate.require_choice(question_type, TYPES, "Question type")
    marks = validate.parse_int(marks, "Marks", 1, 100)

    if question_type == "tf":
        options = list(TRUE_FALSE_OPTIONS)
    else:
        # Keep only the option boxes that were filled in. Removing blanks
        # shifts positions, so the correct answer's index moves with it.
        filled = []
        new_answer_index = None
        for position, option in enumerate(options):
            if option.strip() != "":
                if position == answer_index:
                    new_answer_index = len(filled)
                filled.append(option.strip())
        if len(filled) < 2:
            raise ValueError("A multiple-choice question needs at least 2 options.")
        if len(set(filled)) != len(filled):
            raise ValueError("Two options have the same text.")
        if answer_index is not None and new_answer_index is None:
            raise ValueError("The option marked as correct is empty.")
        options = filled
        answer_index = new_answer_index

    if answer_index is None or answer_index < 0 or answer_index >= len(options):
        raise ValueError("Mark which option is the correct answer.")

    return {
        "subject": subject,
        "difficulty": difficulty,
        "type": question_type,
        "text": text,
        "options": options,
        "answer_index": answer_index,
        "marks": marks,
    }


def add_question(questions, subject, difficulty, question_type, text, options, answer_index, marks):
    """Validate, give the question a new ID and add it to the bank."""
    question = check_question(subject, difficulty, question_type, text,
                              options, answer_index, marks)
    question = {"id": storage.next_id(questions, "id", "Q"), **question}
    questions.append(question)
    return question


def update_question(questions, question_id, subject, difficulty, question_type,
                    text, options, answer_index, marks):
    """Replace every field of an existing question (the ID stays the same)."""
    question = find_question(questions, question_id)
    if question is None:
        raise ValueError("That question no longer exists.")
    question.update(check_question(subject, difficulty, question_type, text,
                                   options, answer_index, marks))
    return question


def delete_question(questions, exams, question_id):
    """Delete a question unless an exam still uses it."""
    for exam in exams:
        if question_id in exam["question_ids"]:
            raise ValueError(f"{question_id} is used in exam {exam['code']}. "
                             "Remove that exam first.")
    question = find_question(questions, question_id)
    if question is not None:
        questions.remove(question)


def check_editable(exams, results, question_id):
    """Refuse to edit a question that students have already answered.

    Their stored answers are positions in its options list, so changing
    the options would break their results.
    """
    for exam in exams:
        if question_id in exam["question_ids"]:
            for attempt in results:
                if attempt["exam_code"] == exam["code"]:
                    raise ValueError(f"{question_id} is in exam {exam['code']}, which students "
                                     "have already taken. Their results depend on it, so it "
                                     "cannot be changed. Add a new question instead.")


def find_question(questions, question_id):
    """Return the question with this ID, or None."""
    for question in questions:
        if question["id"] == question_id:
            return question
    return None


def search_questions(questions, keyword="", subject="", difficulty=""):
    """Return questions matching a keyword and optional subject/difficulty."""
    keyword = keyword.strip().lower()
    matches = []
    for question in questions:
        if subject and question["subject"] != subject:
            continue
        if difficulty and question["difficulty"] != difficulty:
            continue
        searchable = (question["id"] + " " + question["text"]).lower()
        if keyword and keyword not in searchable:
            continue
        matches.append(question)
    return matches


def subjects(questions):
    """All subject names in the bank, sorted, without duplicates."""
    names = set()
    for question in questions:
        names.add(question["subject"])
    return sorted(names)
