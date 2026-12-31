import re

NUMBER_WORDS = {
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10
}

BRANCHES = ("CSE", "ECE", "IT")
NUMBER = r"(?:\d+(?:\.\d+)?)"
LIMIT = r"(?:one|two|three|four|five|six|seven|eight|nine|ten|\d+)"


def _number(value):
    value = value.lower()
    if value in NUMBER_WORDS:
        return NUMBER_WORDS[value]
    if value.isdigit():
        return int(value)
    return None


def _normalise(question):
    if not isinstance(question, str):
        return None
    return " ".join(question.lower().strip().rstrip("?.!").split())


def _result(sql, parameters=()):
    return sql, parameters


def generate_sql(question):
    text = _normalise(question)
    if not text:
        return None

    if re.search(
        r"\b(delete|drop|update|insert|alter|truncate|create|remove|erase|wipe|change|password|fees|location|salary|address|email|phone|mobile|contact|personal information|predict)\b",
        text
    ):
        return None

    patterns = [
        (
            rf"(?:show|list|find|get) students whose cgpa (greater than|more than|above|less than|below|under|at least|at most|exactly) ({NUMBER})",
            "comparison"
        ),
        (
            rf"(?:show|list|find|get) students with cgpa (greater than|more than|above|less than|below|under|at least|at most|exactly) ({NUMBER})",
            "comparison"
        ),
        (
            rf"(?:show|list|find|get) students with cgpa between ({NUMBER}) and ({NUMBER})",
            "range"
        ),
        (
            rf"(?:show|list|find|get) students whose cgpa between ({NUMBER}) and ({NUMBER})",
            "range"
        ),
        (
            rf"(?:show|list|find|get) courses with (greater than|more than|above|less than|below|under|at least|at most) ({NUMBER}) credits?",
            "credits"
        ),
        (
            rf"(?:show|list|find|get) courses with credits (greater than|more than|above|less than|below|under|at least|at most) ({NUMBER})",
            "credits"
        )
    ]

    for pattern, kind in patterns:
        match = re.fullmatch(pattern, text)
        if not match:
            continue
        first, second = match.groups()
        value = float(second)
        if not 0 <= value <= (10 if kind != "credits" else 10):
            return None
        operators = {
            "greater than": ">",
            "more than": ">",
            "above": ">",
            "less than": "<",
            "below": "<",
            "under": "<",
            "at least": ">=",
            "at most": "<=",
            "exactly": "="
        }
        if kind == "comparison":
            return _result(
                f"SELECT * FROM students WHERE cgpa {operators[first]} ?;",
                (value,)
            )
        return _result(
            f"SELECT * FROM courses WHERE credits {operators[first]} ?;",
            (value,)
        )

    range_patterns = (
        r"(?:show|list|find|get) students whose cgpa between (" + NUMBER + r") and (" + NUMBER + r")",
        r"(?:show|list|find|get) students with cgpa between (" + NUMBER + r") and (" + NUMBER + r")"
    )
    for pattern in range_patterns:
        match = re.fullmatch(pattern, text)
        if match:
            low, high = map(float, match.groups())
            if not 0 <= low <= high <= 10:
                return None
            return _result(
                "SELECT * FROM students WHERE cgpa BETWEEN ? AND ?;",
                (low, high)
            )

    ranking = re.fullmatch(
        rf"(?:show|list|find|get) (?:the )?(top|bottom) ({LIMIT}) students (?:by|according to) cgpa",
        text
    )
    if ranking:
        direction, raw_limit = ranking.groups()
        limit = _number(raw_limit)
        if limit is None or not 1 <= limit <= 1000:
            return None
        order = "DESC" if direction == "top" else "ASC"
        return _result(
            f"SELECT * FROM students ORDER BY cgpa {order} LIMIT ?;",
            (limit,)
        )

    branch = re.fullmatch(
        r"(?:show|list|find|get) students from the (cse|ece|it) (?:department|branch)",
        text
    )
    if branch:
        return _result(
            "SELECT * FROM students WHERE branch = ?;",
            (branch.group(1).upper(),)
        )

    branch_average = re.fullmatch(
        r"(?:show|list|find|get) the average cgpa of (cse|ece|it) students",
        text
    )
    if branch_average:
        return _result(
            "SELECT AVG(cgpa) FROM students WHERE branch = ?;",
            (branch_average.group(1).upper(),)
        )

    if re.fullmatch(
        r"(?:show|list|find|get) the average cgpa(?: of all students| overall| in the college)?",
        text
    ):
        return _result("SELECT AVG(cgpa) FROM students;")

    if re.fullmatch(
        r"(?:show|list|find|get) (?:the )?(?:total number of students|student count|number of students)",
        text
    ) or re.fullmatch(r"how many students are there", text):
        return _result("SELECT COUNT(*) FROM students;")

    if re.fullmatch(r"(?:show|list|get) all students", text):
        return _result("SELECT * FROM students;")

    if re.fullmatch(r"how many students are in each branch", text):
        return _result(
            "SELECT branch, COUNT(*) FROM students GROUP BY branch;"
        )

    return None


def execute_question(connection, question):
    generated = generate_sql(question)
    if generated is None:
        return None
    sql, parameters = generated
    return connection.execute(sql, parameters).fetchall()
