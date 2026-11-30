"""Building exams from the question bank.

Owner: Member 4
"""

import random

import questions as question_bank
import storage
import validate


def create_exam(exams, questions, title, subject, question_ids, duration_min, pass_mark):
    """Validate the settings, then add a new exam. Returns the new exam."""
    title = validate.require_text(title, "Exam title")
    subject = validate.require_text(subject, "Subject")
    duration_min = validate.parse_int(duration_min, "Duration", 1, 180)
    pass_mark = validate.parse_int(pass_mark, "Pass mark", 1, 100)

    if len(question_ids) == 0:
        raise ValueError("Choose at least one question.")
    for question_id in question_ids:
        if question_bank.find_question(questions, question_id) is None:
            raise ValueError(f"Question {question_id} does not exist.")

    exam = {
        "code": storage.next_id(exams, "code", "EX"),
        "title": title,
        "subject": subject,
        "duration_min": duration_min,
        "question_ids": list(question_ids),
        "pass_mark": pass_mark,
    }
    exams.append(exam)
    return exam


def random_question_ids(questions, subject, count, difficulty=""):
    """Pick `count` random question IDs from one subject."""
    pool = question_bank.search_questions(questions, subject=subject, difficulty=difficulty)
    count = validate.parse_int(count, "Number of questions", 1, 100)
    if count > len(pool):
        raise ValueError(f"Only {len(pool)} questions match that subject.")
    chosen = random.sample(pool, count)
    ids = []
    for question in chosen:
        ids.append(question["id"])
    return ids


def count_attempts(results, code):
    """How many students have taken this exam."""
    count = 0
    for attempt in results:
        if attempt["exam_code"] == code:
            count += 1
    return count


def delete_exam(exams, results, code):
    """Delete an exam together with every result for it.

    The results have to go too: without their exam they could not be shown
    or marked. Returns how many results were deleted.
    """
    exam = find_exam(exams, code)
    if exam is not None:
        exams.remove(exam)
    kept = [attempt for attempt in results if attempt["exam_code"] != code]
    removed = len(results) - len(kept)
    results[:] = kept   # change the list in place so every screen sees it
    return removed


def find_exam(exams, code):
    """Return the exam with this code, or None."""
    for exam in exams:
        if exam["code"] == code:
            return exam
    return None


def exam_questions(exam, questions):
    """The full question records for an exam, in exam order."""
    result = []
    for question_id in exam["question_ids"]:
        question = question_bank.find_question(questions, question_id)
        if question is not None:
            result.append(question)
    return result


def total_marks(exam, questions):
    """Sum of the marks of every question in the exam."""
    total = 0
    for question in exam_questions(exam, questions):
        total += question["marks"]
    return total
