"""Sample data so the program has something to show on first run.

Owner: Member 3

Run directly to RESET all data back to the samples:
    python seed_data.py

The samples are 2 accounts, 100 questions in 6 subjects (40 easy, 34 medium,
26 hard), 7 exams and no results - nobody has taken an exam yet.
"""

import storage

USERS = [
    {"user_id": "admin", "name": "Course Instructor", "password": "admin123", "role": "admin"},
    {"user_id": "s001", "name": "Sara Ahmed", "password": "pass123", "role": "student"},
]

TF = ["True", "False"]

# (subject, difficulty, type, text, options, answer_index, marks)
# IDs are given in this order: the first row is Q001, the last is Q100.
QUESTIONS = [
    # ---------------------------------------------------------- Python Basics  Q001-Q020
    ("Python Basics", "easy", "tf", "Python variable names are case-sensitive.",
     TF, 0, 1),
    ("Python Basics", "easy", "mcq", "What type does input() return by default?",
     ["String", "Integer", "Float", "Boolean"], 0, 2),
    ("Python Basics", "easy", "mcq", "Which operator gives the remainder of a division?",
     ["/", "//", "**", "%"], 3, 2),
    ("Python Basics", "easy", "mcq", 'What does  len("hello")  return?',
     ["4", "5", "6", "hello"], 1, 2),
    ("Python Basics", "easy", "mcq", 'Which call converts the string "42" to an integer?',
     ['str("42")', 'float("42")', 'int("42")', 'num("42")'], 2, 2),
    ("Python Basics", "easy", "mcq", "Which symbol starts a comment in Python?",
     ["//", "--", "/*", "#"], 3, 2),
    ("Python Basics", "easy", "tf", "In Python,  10 / 2  gives the integer 5.",
     TF, 1, 1),
    ("Python Basics", "easy", "mcq", "What is the output of  print(2 ** 3)?",
     ["6", "8", "9", "5"], 1, 2),
    ("Python Basics", "medium", "mcq", "What is the output of  print(7 // 2)?",
     ["3.5", "4", "3", "2"], 2, 3),
    ("Python Basics", "medium", "mcq", 'What is the output of  print("ab" * 3)?',
     ["ab3", "An error", "aaabbb", "ababab"], 3, 3),
    ("Python Basics", "medium", "mcq", "What is the output of  print(type(3.0))?",
     ["<class 'float'>", "<class 'int'>", "<class 'str'>", "<class 'double'>"], 0, 3),
    ("Python Basics", "medium", "mcq", "What is the output of  print(10 % 3 + 2)?",
     ["3", "5", "1", "4"], 0, 3),
    ("Python Basics", "medium", "mcq", 'What is the output of  print("Python"[1])?',
     ["P", "y", "t", "An error"], 1, 3),
    ("Python Basics", "medium", "tf", "The expression  5 == 5.0  is True in Python.",
     TF, 0, 2),
    ("Python Basics", "medium", "mcq", "Which of these is NOT a valid variable name?",
     ["my_var", "_count", "2nd_value", "value2"], 2, 3),
    ("Python Basics", "hard", "mcq", 'What is the output of  print("Python"[-3:])?',
     ["hon", "Pyt", "tho", "noh"], 0, 4),
    ("Python Basics", "hard", "mcq", 'What is the output of  print(int("7") + float("2.5"))?',
     ["9.5", "72.5", "9", "An error"], 0, 4),
    ("Python Basics", "hard", "mcq", "What is the output of  print(-7 // 2)?",
     ["-3", "-4", "-3.5", "3"], 1, 4),
    ("Python Basics", "hard", "mcq", 'What is the output of  print(bool("False"))?',
     ["False", "None", "An error", "True"], 3, 4),
    ("Python Basics", "hard", "mcq", 'What is the output of  print(3 * "2" + "1")?',
     ["7", "2221", "61", "An error"], 1, 4),

    # ---------------------------------------------------------- Control Flow  Q021-Q040
    ("Control Flow", "easy", "mcq", "Which keyword checks another condition after an if?",
     ["else if", "then", "elseif", "elif"], 3, 2),
    ("Control Flow", "easy", "mcq", "Which keyword leaves a loop immediately?",
     ["stop", "exit", "break", "continue"], 2, 2),
    ("Control Flow", "easy", "mcq", "Which numbers does  range(5)  produce?",
     ["1 to 5", "0 to 5", "0 to 4", "1 to 4"], 2, 2),
    ("Control Flow", "easy", "tf", "A while loop keeps running as long as its condition is True.",
     TF, 0, 1),
    ("Control Flow", "easy", "mcq", "Which keyword skips the rest of the current loop iteration?",
     ["continue", "pass", "break", "skip"], 0, 2),
    ("Control Flow", "easy", "tf", "Python uses indentation to mark the body of an if statement.",
     TF, 0, 1),
    ("Control Flow", "easy", "mcq", "How many times does the body of  for i in range(3):  run?",
     ["2", "3", "4", "Forever"], 1, 2),
    ("Control Flow", "easy", "mcq", 'Which operator means "not equal to"?',
     ["!=", "<>", "=!", "=/="], 0, 2),
    ("Control Flow", "medium", "mcq", 'What is printed by  for i in range(1, 4): print(i, end="")?',
     ["0123", "123", "1234", "234"], 1, 3),
    ("Control Flow", "medium", "mcq", 'x = 7.  What does  print("big" if x > 5 else "small")  show?',
     ["big", "small", "True", "An error"], 0, 3),
    ("Control Flow", "medium", "mcq", "Which numbers does  range(2, 10, 3)  produce?",
     ["2, 5, 8", "2, 5, 8, 11", "3, 6, 9", "2, 4, 6, 8"], 0, 3),
    ("Control Flow", "medium", "mcq", "n = 0.  Then  while n < 10: n += 3  runs.  What is n at the end?",
     ["9", "10", "12", "3"], 2, 3),
    ("Control Flow", "medium", "tf", "The pass statement does nothing; it is only a placeholder.",
     TF, 0, 2),
    ("Control Flow", "medium", "mcq", 'What is printed by  for c in "abc": print(c.upper(), end="")?',
     ["abc", "An error", "A B C", "ABC"], 3, 3),
    ("Control Flow", "medium", "mcq", "x = 15.  Which condition is True?",
     ["x > 10 and x < 12", "x < 10 or x > 20", "not x > 10", "x % 5 == 0"], 3, 3),
    ("Control Flow", "hard", "mcq",
     "A loop over range(5) prints each i with no spaces, but breaks as soon as i equals 3.  What is printed?",
     ["012", "0123", "01234", "0124"], 0, 4),
    ("Control Flow", "hard", "mcq",
     "A loop over range(6) uses continue to skip every even i and prints the rest with no spaces.  What is printed?",
     ["024", "135", "12345", "0246"], 1, 4),
    ("Control Flow", "hard", "mcq",
     'How many times is "hi" printed by two nested loops: the outer over range(3), the inner over range(2)?',
     ["5", "2", "3", "6"], 3, 4),
    ("Control Flow", "hard", "mcq",
     "total starts at 0.  A loop adds every i in range(1, 6) to total.  What is total at the end?",
     ["15", "10", "21", "5"], 0, 4),
    ("Control Flow", "hard", "mcq", "x = 0.  What does  print(x > 0 or x == 0 and not x)  show?",
     ["True", "False", "0", "An error"], 0, 4),

    # ---------------------------------------------------------- Functions  Q041-Q055
    ("Functions", "easy", "mcq", "Which keyword defines a function?",
     ["def", "func", "function", "define"], 0, 2),
    ("Functions", "easy", "mcq", "Which keyword sends a value back from a function?",
     ["return", "send", "give", "output"], 0, 2),
    ("Functions", "easy", "tf", "A function can be called many times after it is defined.",
     TF, 0, 1),
    ("Functions", "easy", "mcq", "What does a function return if it has no return statement?",
     ["0", "An empty string", "None", "False"], 2, 2),
    ("Functions", "easy", "mcq", "In  def greet(name):  what is name called?",
     ["A return value", "A parameter", "A module", "A loop variable"], 1, 2),
    ("Functions", "easy", "tf", "A variable created inside a function can be used anywhere in the program.",
     TF, 1, 1),
    ("Functions", "medium", "mcq", "def add(a, b=2): return a + b.  What does  add(3)  return?",
     ["5", "3", "6", "An error"], 0, 3),
    ("Functions", "medium", "mcq", "def f(x): return x * 2.  What does  f(f(3))  return?",
     ["6", "9", "12", "36"], 2, 3),
    ("Functions", "medium", "mcq", "Which built-in function returns the largest item?",
     ["big()", "top()", "max()", "largest()"], 2, 3),
    ("Functions", "medium", "mcq", 'def show(): print("hi").  What does  print(show())  display?',
     ["hi", "hi, then None", "None", "An error"], 1, 3),
    ("Functions", "medium", "tf", "A function can return two values at once, e.g.  return a, b",
     TF, 0, 2),
    ("Functions", "hard", "mcq",
     "def f(n): return 1 if n <= 1 else n * f(n - 1).  What does  f(4)  return?",
     ["4", "10", "24", "16"], 2, 4),
    ("Functions", "hard", "mcq",
     "x = 5.  def change(): x = 10.  After change() runs, what is the global x?",
     ["10", "An error", "None", "5"], 3, 4),
    ("Functions", "hard", "mcq", "def f(a, *rest): return len(rest).  What does  f(1, 2, 3)  return?",
     ["3", "2", "1", "0"], 1, 4),
    ("Functions", "hard", "mcq", "For  def f(a, b):  which call passes b by keyword correctly?",
     ["f(1, 2)", "f(b=2, 1)", "f(1, b=2)", "f(a, b)"], 2, 4),

    # ---------------------------------------------------------- Data Structures  Q056-Q075
    ("Data Structures", "easy", "mcq", "Which brackets create a list?",
     ["( )", "< >", "{ }", "[ ]"], 3, 2),
    ("Data Structures", "easy", "mcq", "What is the index of the first item in a list?",
     ["1", "It depends", "-1", "0"], 3, 2),
    ("Data Structures", "easy", "mcq", "Which method adds one item to the end of a list?",
     ["add()", "push()", "append()", "put()"], 2, 2),
    ("Data Structures", "easy", "tf", "A tuple can be changed after it is created.",
     TF, 1, 1),
    ("Data Structures", "easy", "mcq", 'How do you get the value stored under the key "name" in dictionary d?',
     ["d.name", 'd["name"]', "d(name)", "d->name"], 1, 2),
    ("Data Structures", "easy", "mcq", "What does  len([4, 8, 15])  return?",
     ["3", "2", "4", "27"], 0, 2),
    ("Data Structures", "easy", "tf", "A set can store the same value twice.",
     TF, 1, 1),
    ("Data Structures", "easy", "mcq", "Which data type stores key-value pairs?",
     ["list", "tuple", "dictionary", "string"], 2, 2),
    ("Data Structures", "medium", "mcq", "nums = [10, 20, 30, 40].  What is  nums[1:3]?",
     ["[10, 20]", "[20, 30]", "[20, 30, 40]", "[10, 20, 30]"], 1, 3),
    ("Data Structures", "medium", "mcq", "nums = [3, 1, 2].  After  nums.sort()  what is nums?",
     ["[3, 1, 2]", "None", "[3, 2, 1]", "[1, 2, 3]"], 3, 3),
    ("Data Structures", "medium", "mcq", "What is  len({1, 2, 2, 3, 3, 3})?",
     ["6", "3", "4", "1"], 1, 3),
    ("Data Structures", "medium", "mcq", 'd = {"a": 1, "b": 2}.  What does  d.get("c", 0)  return?',
     ["None", "An error", "0", "2"], 2, 3),
    ("Data Structures", "medium", "mcq", "What is  [1, 2] + [3]?",
     ["[1, 2, 3]", "[4, 2]", "[[1, 2], 3]", "An error"], 0, 3),
    ("Data Structures", "medium", "mcq", "Which method removes and returns the last item of a list?",
     ["remove()", "last()", "delete()", "pop()"], 3, 3),
    ("Data Structures", "medium", "tf", "Dictionary keys must be unique.",
     TF, 0, 2),
    ("Data Structures", "hard", "mcq", "What is  [x * x for x in range(4)]?",
     ["[1, 4, 9, 16]", "[0, 1, 2, 3]", "[0, 2, 4, 6]", "[0, 1, 4, 9]"], 3, 4),
    ("Data Structures", "hard", "mcq", "a = [1, 2].  b = a.  b.append(3).  What is a now?",
     ["[1, 2]", "[1, 2, 3]", "[3]", "An error"], 1, 4),
    ("Data Structures", "hard", "mcq", "What is  {1, 2, 3} & {2, 3, 4}?",
     ["{2, 3}", "{1, 2, 3, 4}", "{1, 4}", "{}"], 0, 4),
    ("Data Structures", "hard", "mcq", "m = [[1, 2], [3, 4]].  What is  m[1][0]?",
     ["1", "2", "3", "4"], 2, 4),
    ("Data Structures", "hard", "mcq",
     'd = {"x": 1}.  Then  d["x"] += 5  and  d["y"] = 2.  What are len(d) and d["x"]?',
     ["1 and 6", "2 and 6", "2 and 1", "2 and 5"], 1, 4),

    # ---------------------------------------------------------- Files & Exceptions  Q076-Q085
    ("Files & Exceptions", "easy", "mcq", "Which open() mode opens a file for reading?",
     ['"w"', '"x"', '"a"', '"r"'], 3, 2),
    ("Files & Exceptions", "easy", "mcq", "Which keyword catches an error raised inside a try block?",
     ["catch", "except", "rescue", "handle"], 1, 2),
    ("Files & Exceptions", "easy", "tf", 'Opening a file with mode "w" erases what was in it.',
     TF, 0, 1),
    ("Files & Exceptions", "easy", "mcq", 'Which error does  int("abc")  raise?',
     ["TypeError", "IndexError", "NameError", "ValueError"], 3, 2),
    ("Files & Exceptions", "medium", "mcq", "Which open() mode adds text to the end of a file without erasing it?",
     ['"r"', '"w"', '"a"', '"e"'], 2, 3),
    ("Files & Exceptions", "medium", "mcq", 'Why write  with open("data.txt") as f:  instead of plain open()?',
     ["It reads faster", "It encrypts the file", "It makes a backup", "It closes the file automatically"], 3, 3),
    ("Files & Exceptions", "medium", "mcq", "Which error does  [1, 2, 3][5]  raise?",
     ["KeyError", "ValueError", "IndexError", "TypeError"], 2, 3),
    ("Files & Exceptions", "hard", "mcq", "In  try / except / finally,  when does the finally block run?",
     ["Only if there is an error", "Only if there is no error", "Always", "Never"], 2, 4),
    ("Files & Exceptions", "hard", "mcq", "Which function writes a Python list to an open file as JSON?",
     ["json.load", "json.dump", "json.read", "json.write"], 1, 4),
    ("Files & Exceptions", "hard", "mcq",
     'try runs  print(1 / 0)  and  except ZeroDivisionError  runs  print("oops").  What is printed?',
     ["oops", "0", "An error message", "inf"], 0, 4),

    # ---------------------------------------------------------- Computer Fundamentals  Q086-Q100
    ("Computer Fundamentals", "easy", "mcq", "Which component carries out program instructions?",
     ["RAM", "CPU", "Hard disk", "Monitor"], 1, 2),
    ("Computer Fundamentals", "easy", "mcq", "Which of these is an input device?",
     ["Printer", "Speaker", "Keyboard", "Monitor"], 2, 2),
    ("Computer Fundamentals", "easy", "tf", "RAM keeps its contents when the power is turned off.",
     TF, 1, 1),
    ("Computer Fundamentals", "easy", "mcq", "How many bits are in one byte?",
     ["4", "32", "16", "8"], 3, 2),
    ("Computer Fundamentals", "easy", "mcq", "Which of these is an operating system?",
     ["Python", "Windows", "Chrome", "Excel"], 1, 2),
    ("Computer Fundamentals", "easy", "tf",
     "Compilers and interpreters both translate code so the computer can run it.",
     TF, 0, 1),
    ("Computer Fundamentals", "medium", "mcq", "What is the binary number 1011 in decimal?",
     ["9", "10", "13", "11"], 3, 3),
    ("Computer Fundamentals", "medium", "mcq", "What is the decimal number 6 in binary?",
     ["110", "101", "111", "011"], 0, 3),
    ("Computer Fundamentals", "medium", "mcq", "Which of these is the fastest storage?",
     ["Hard disk", "SSD", "CPU cache", "USB flash drive"], 2, 3),
    ("Computer Fundamentals", "medium", "mcq", "What does an IP address identify?",
     ["A program on a computer", "A user's password", "A file on a disk", "A device on a network"], 3, 3),
    ("Computer Fundamentals", "medium", "tf", "Python is an interpreted language.",
     TF, 0, 2),
    ("Computer Fundamentals", "hard", "mcq", "How many different values can 8 bits represent?",
     ["8", "128", "255", "256"], 3, 4),
    ("Computer Fundamentals", "hard", "mcq", "What is the hexadecimal number 1F in decimal?",
     ["31", "15", "25", "16"], 0, 4),
    ("Computer Fundamentals", "hard", "mcq", "How many bytes are in 1 KiB (a binary kilobyte)?",
     ["1000", "1024", "512", "2048"], 1, 4),
    ("Computer Fundamentals", "hard", "mcq", "Which step comes first when the CPU runs an instruction?",
     ["Execute", "Decode", "Fetch", "Store"], 2, 4),
]

EXAMS = [
    {"code": "EX001", "title": "Python Basics Quiz", "subject": "Python Basics", "duration_min": 15,
     "question_ids": ["Q001", "Q002", "Q003", "Q008", "Q009", "Q010", "Q012", "Q013", "Q016", "Q018"],
     "pass_mark": 60},
    {"code": "EX002", "title": "Control Flow Test", "subject": "Control Flow", "duration_min": 15,
     "question_ids": ["Q021", "Q022", "Q023", "Q027", "Q029", "Q030", "Q031", "Q035", "Q036", "Q039"],
     "pass_mark": 60},
    {"code": "EX003", "title": "Functions Quiz", "subject": "Functions", "duration_min": 12,
     "question_ids": ["Q041", "Q042", "Q044", "Q047", "Q048", "Q050", "Q052", "Q054"],
     "pass_mark": 50},
    {"code": "EX004", "title": "Data Structures Test", "subject": "Data Structures", "duration_min": 15,
     "question_ids": ["Q056", "Q058", "Q060", "Q061", "Q064", "Q066", "Q067", "Q068", "Q071", "Q072"],
     "pass_mark": 60},
    {"code": "EX005", "title": "Files and Exceptions Quiz", "subject": "Files & Exceptions", "duration_min": 10,
     "question_ids": ["Q076", "Q079", "Q080", "Q082", "Q083", "Q085"],
     "pass_mark": 50},
    {"code": "EX006", "title": "Computer Fundamentals", "subject": "Computer Fundamentals", "duration_min": 12,
     "question_ids": ["Q086", "Q087", "Q089", "Q092", "Q093", "Q094", "Q097", "Q098"],
     "pass_mark": 60},
    {"code": "EX007", "title": "Midterm Practice", "subject": "Mixed topics", "duration_min": 30,
     "question_ids": ["Q004", "Q011", "Q017", "Q025", "Q032", "Q037", "Q045", "Q049", "Q053", "Q057",
                      "Q065", "Q069", "Q073", "Q077", "Q081", "Q084", "Q090", "Q095", "Q099", "Q100"],
     "pass_mark": 60},
]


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


def reset():
    """Overwrite all four data files with the sample data."""
    storage.save("users", USERS)
    storage.save("questions", build_questions())
    storage.save("exams", EXAMS)
    storage.save("results", [])


def ensure_data():
    """On first run (no users yet) fill the data files with samples."""
    if len(storage.load("users")) == 0:
        reset()


if __name__ == "__main__":
    reset()
    print("Sample data written to", storage.DATA_DIR)
