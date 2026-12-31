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


def _number(value):
    value = value.lower()
    if value in NUMBER_WORDS:
        return NUMBER_WORDS[value]
    return int(value)


def generate_sql(question):
    text = " ".join(question.lower().split())

    if re.search(r"\b(delete|drop|update|insert|alter|truncate|create)\b", text):
        return None

    if re.search(r"\b(salary|address|phone number|email|predict)\b", text):
        return None

    range_match = re.search(
        r"\bcgpa\s+between\s+(\d+(?:\.\d+)?)\s+and\s+(\d+(?:\.\d+)?)\b",
        text
    )
    if range_match:
        low, high = map(float, range_match.groups())
        if low > high or low < 0 or high > 10:
            return None
        return (
            "SELECT * FROM students WHERE cgpa BETWEEN ? AND ?;",
            (low, high)
        )

    comparison_match = re.search(
        r"\bcgpa\s+(greater than|less than|at least|at most|above|below|exactly)\s+(\d+(?:\.\d+)?)\b",
        text
    )
    if comparison_match:
        phrase, raw_value = comparison_match.groups()
        operators = {
            "greater than": ">",
            "less than": "<",
            "at least": ">=",
            "at most": "<=",
            "above": ">",
            "below": "<",
            "exactly": "="
        }
        value = float(raw_value)
        if value < 0 or value > 10:
            return None
        operator = operators[phrase]
        return (
            f"SELECT * FROM students WHERE cgpa {operator} ?;",
            (value,)
        )

    top_match = re.search(
        r"\b(top|bottom)\s+(one|two|three|four|five|six|seven|eight|nine|ten|\d+)\s+students?\b",
        text
    )
    if top_match and re.search(r"\b(cgpa|academically|performance|rank)\b", text):
        direction, raw_limit = top_match.groups()
        limit = _number(raw_limit)
        sql_direction = "DESC" if direction == "top" else "ASC"
        return (
            f"SELECT * FROM students ORDER BY cgpa {sql_direction} LIMIT ?;",
            (limit,)
        )

    if re.search(r"\b(students?|learners?)\b", text):
        branch_match = re.search(r"\b(CSE|ECE|IT)\b", question, re.IGNORECASE)
        if branch_match and re.search(r"\b(branch|department|stream|studying|studies|belonging|from|of|in)\b", text):
            branch = branch_match.group(1).upper()
            return (
                "SELECT * FROM students WHERE branch = ?;",
                (branch,)
            )

    return None


def execute_question(connection, question):
    generated = generate_sql(question)
    if generated is None:
        return None
    sql, parameters = generated
    return connection.execute(sql, parameters).fetchall()
