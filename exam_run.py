"""Running an exam: the session, the timer and the marking.

Owner: Member 5

This module follows algorithms B and C from the Phase 1 plan. A "session"
is a dictionary holding everything about one student's exam in progress.
"""

import random
import time

import exams as exam_builder


def start_session(exam, questions, student_id):
    """Create a new exam session (algorithm main steps 10-11)."""
    exam_qs = exam_builder.exam_questions(exam, questions)

    # Each multiple-choice question gets its own shuffled option order, so
    # the correct answer is not always in the same place.
    # display_orders[q][d] = the ORIGINAL option index shown at position d.
    display_orders = []
    for question in exam_qs:
        order = list(range(len(question["options"])))
        if question["type"] == "mcq":
            random.shuffle(order)
        display_orders.append(order)

    return {
        "exam": exam,
        "student_id": student_id,
        "questions": exam_qs,
        "display_orders": display_orders,
        "answers": [None] * len(exam_qs),   # original option index, or None
        "index": 0,                         # i in the flowchart
        "start_time": time.time(),
        "duration_sec": exam["duration_min"] * 60,
    }


def displayed_options(session, question_number):
    """The option texts for one question, in the order the student sees them."""
    question = session["questions"][question_number]
    shown = []
    for original_index in session["display_orders"][question_number]:
        shown.append(question["options"][original_index])
    return shown


def choose(session, question_number, display_position):
    """Store an answer. The click position is converted back to the
    original option index, which is what gets compared with the key."""
    order = session["display_orders"][question_number]
    if display_position < 0 or display_position >= len(order):
        raise ValueError("That option does not exist.")
    session["answers"][question_number] = order[display_position]


def chosen_position(session, question_number):
    """Which displayed position is currently selected, or None."""
    answer = session["answers"][question_number]
    if answer is None:
        return None
    return session["display_orders"][question_number].index(answer)


def elapsed_seconds(session):
    return int(time.time() - session["start_time"])


def seconds_left(session):
    return max(0, session["duration_sec"] - elapsed_seconds(session))


def answered_count(session):
    count = 0
    for answer in session["answers"]:
        if answer is not None:
            count += 1
    return count


def mark(exam, exam_qs, answers):
    """Compare each answer with the key (algorithm C, steps 1-3).

    Returns (score, total, percent, status, review). Used both when an exam
    is submitted and when a stored attempt is reviewed later.
    """
    score = 0
    total = 0
    review = []
    for question, answer in zip(exam_qs, answers):
        correct = answer == question["answer_index"]
        earned = question["marks"] if correct else 0
        score += earned
        total += question["marks"]

        chosen_text = None
        if answer is not None:
            chosen_text = question["options"][answer]
        review.append({
            "question": question,
            "chosen_text": chosen_text,
            "correct_text": question["options"][question["answer_index"]],
            "correct": correct,
            "earned": earned,
            "marks": question["marks"],
        })

    percent = round(score / total * 100, 1) if total > 0 else 0.0
    status = "PASS" if percent >= exam["pass_mark"] else "FAIL"
    return score, total, percent, status, review


def finish(session, results):
    """Mark the session and add the attempt to results (algorithm C, step 4).

    The caller saves results.json afterwards. Returns the new attempt.
    """
    score, total, percent, status, _review = mark(
        session["exam"], session["questions"], session["answers"])
    attempt = {
        "student_id": session["student_id"],
        "exam_code": session["exam"]["code"],
        "answers": list(session["answers"]),
        "score": score,
        "total": total,
        "percent": percent,
        "status": status,
        "time_taken_sec": min(elapsed_seconds(session), session["duration_sec"]),
        "timestamp": time.strftime("%Y-%m-%d %H:%M"),
    }
    results.append(attempt)
    return attempt


def find_attempt(results, student_id, exam_code):
    """A student's attempt at an exam, or None if they have not taken it."""
    for attempt in results:
        if attempt["student_id"] == student_id and attempt["exam_code"] == exam_code:
            return attempt
    return None
