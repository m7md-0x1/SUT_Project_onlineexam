"""Statistics for the instructor.

Owner: Member 4
"""

import exams as exam_builder


def attempts_for_exam(results, code):
    matching = []
    for attempt in results:
        if attempt["exam_code"] == code:
            matching.append(attempt)
    return matching


def exam_summary(results, code):
    """Count, average, highest, lowest and pass rate for one exam."""
    attempts = attempts_for_exam(results, code)
    if len(attempts) == 0:
        return {"attempts": 0, "average": 0, "highest": 0,
                "lowest": 0, "passed": 0, "pass_rate": 0}

    percents = []
    passed = 0
    for attempt in attempts:
        percents.append(attempt["percent"])
        if attempt["status"] == "PASS":
            passed += 1

    return {
        "attempts": len(attempts),
        "average": round(sum(percents) / len(percents), 1),
        "highest": max(percents),
        "lowest": min(percents),
        "passed": passed,
        "pass_rate": round(passed / len(attempts) * 100),
    }


def score_distribution(results, code):
    """How many attempts fall in each 10% band: [0-9, 10-19, ... 90-100]."""
    bands = [0] * 10
    for attempt in attempts_for_exam(results, code):
        band = min(int(attempt["percent"] // 10), 9)
        bands[band] += 1
    return bands


def weak_questions(exam, questions, results, limit=5):
    """Questions most often answered wrongly, worst first.

    Returns a list of (question, wrong_count, attempt_count, wrong_percent).
    """
    exam_qs = exam_builder.exam_questions(exam, questions)
    attempts = attempts_for_exam(results, exam["code"])
    if len(attempts) == 0:
        return []

    rows = []
    for position, question in enumerate(exam_qs):
        wrong = 0
        for attempt in attempts:
            if attempt["answers"][position] != question["answer_index"]:
                wrong += 1
        rows.append((question, wrong, len(attempts), round(wrong / len(attempts) * 100)))

    rows.sort(key=lambda row: row[3], reverse=True)
    return rows[:limit]


def overall_numbers(data):
    """Headline figures for the whole system."""
    percents = []
    for attempt in data["results"]:
        percents.append(attempt["percent"])
    students = 0
    for user in data["users"]:
        if user["role"] == "student":
            students += 1
    average = round(sum(percents) / len(percents), 1) if percents else 0
    return {
        "questions": len(data["questions"]),
        "exams": len(data["exams"]),
        "students": students,
        "attempts": len(percents),
        "average": average,
    }
