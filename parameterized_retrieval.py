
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
    return NUMBER_WORDS.get(value, int(value) if value.isdigit() else None)


def generate_sql(question):
    text = " ".join(question.lower().split())

    if re.search(
        r"\b(delete|drop|update|insert|alter|truncate|create|remove|erase|wipe|change|password|fees|location)\b",
        text
    ):
        return None

    
    if re.search(
        r"\b(salary|address|email|e-mail|phone|mobile|contact details|"
        r"personal information|predict)\b",
        text
    ):
        return None

        return None

    if re.search(
        r"\b(previous|prior|last)\s+cgpa\b",
        text
    ):
        return (
            "SELECT name, cgpa, "
            "LAG(cgpa) OVER (ORDER BY student_id) AS previous_cgpa "
            "FROM students ORDER BY student_id;",
            ()
        )

    if re.search(
        r"\b(top|highest|best)\s+(one|two|three|four|five|six|seven|eight|nine|ten|\d+)\s+"
        r"students?\s+(from|in|of)\s+every\s+(branch|department)\b|"
        r"\b(top|best)\s+(one|two|three|four|five|six|seven|eight|nine|ten|\d+)\s+"
        r"students?\s+from\s+every\s+(branch|department)\b",
        text
    ):
        match = re.search(
            r"\b(?:top|highest|best)\s+"
            r"(one|two|three|four|five|six|seven|eight|nine|ten|\d+)\s+students?\b",
            text
        )
        if match:
            limit = _number(match.group(1))
            if limit is None or not 1 <= limit <= 1000:
                return None
            return (
                "WITH ranked_students AS ("
                "SELECT name, branch, cgpa, "
                "ROW_NUMBER() OVER ("
                "PARTITION BY branch ORDER BY cgpa DESC, student_id"
                ") AS position FROM students"
                ") SELECT name, branch, cgpa FROM ranked_students "
                "WHERE position <= ?;",
                (limit,)
            )

    if re.search(
        r"\b(branch|department)\s+average\b|\baverage\s+(cgpa\s+)?"
        r"(of\s+)?(their\s+)?(branch|department)\b",
        text
    ) and re.search(r"\b(better|higher|above|greater|more)\b", text):
        return (
            "SELECT s.name, s.branch, s.cgpa FROM students s "
            "WHERE s.cgpa > ("
            "SELECT AVG(s2.cgpa) FROM students s2 "
            "WHERE s2.branch = s.branch"
            ");",
            ()
        )

    if re.search(
        r"\b(professor|faculty)\b", text
    ) and re.search(
        r"\b(most|highest|maximum)\b", text
    ) and re.search(
        r"\b(registrations?|enrollments?|students?)\b", text
    ):
        return (
            "WITH faculty_counts AS ("
            "SELECT f.faculty_id, f.name, "
            "COUNT(e.enrollment_id) AS total_enrollments "
            "FROM faculty f "
            "LEFT JOIN courses c ON f.faculty_id = c.faculty_id "
            "LEFT JOIN enrollments e ON c.course_id = e.course_id "
            "GROUP BY f.faculty_id, f.name"
            ") SELECT name, total_enrollments FROM faculty_counts "
            "WHERE total_enrollments = ("
            "SELECT MAX(total_enrollments) FROM faculty_counts"
            ");",
            ()
        )

    if re.search(
        r"\bcourses?\b", text
    ) and re.search(
        r"\b(enrollment|enrollments|students|registrations)\b", text
    ) and re.search(
        r"\b(average|mean)\b", text
    ) and re.search(
        r"\b(above|greater|more|higher|exceed)\b", text
    ):
        return (
            "WITH course_counts AS ("
            "SELECT c.course_id, c.course_name, "
            "COUNT(e.enrollment_id) AS enrollment_count "
            "FROM courses c "
            "LEFT JOIN enrollments e ON c.course_id = e.course_id "
            "GROUP BY c.course_id, c.course_name"
            "), average_count AS ("
            "SELECT AVG(enrollment_count) AS average_enrollments "
            "FROM course_counts"
            ") SELECT cc.course_name, cc.enrollment_count "
            "FROM course_counts cc CROSS JOIN average_count ac "
            "WHERE cc.enrollment_count > ac.average_enrollments;",
            ()
        )

    if re.search(
        r"\b(subjects?|courses?)\b", text
    ) and re.search(
        r"\b(no|without|never)\b", text
    ) and re.search(
        r"\b(students?|enrollments?|taking)\b", text
    ):
        return (
            "SELECT c.course_name FROM courses c "
            "LEFT JOIN enrollments e ON c.course_id = e.course_id "
            "WHERE e.enrollment_id IS NULL;",
            ()
        )

    if re.search(
        r"\b(students?|learners?)\b", text
    ) and re.search(
        r"\b(not registered|not enrolled|no courses|without a course|"
        r"without courses|never registered|not taking)\b", text
    ):
        return (
            "SELECT s.name FROM students s "
            "LEFT JOIN enrollments e ON s.student_id = e.student_id "
            "WHERE e.enrollment_id IS NULL;",
            ()
        )

    branch_average_question = re.search(
        r"\b(average|mean)\b.*\b(cse|ece|it)\b.*\b(students?|branch|department)\b",
        text
    )

    if re.search(r"\b(not|exclude|except)\b", text) or (
        not branch_average_question
        and re.search(r"\b(cse|ece)\b|\bit (branch|department|students)\b|\bfrom it\b", text)
        and re.search(r"\b(cgpa|top|bottom)\b", text)
    ):
        return None

    range_match = re.search(
        r"\bcgpa\s+between\s+(\d+(?:\.\d+)?)\s+and\s+(\d+(?:\.\d+)?)\b",
        text
    )

    if range_match:
        low, high = map(float, range_match.groups())
        if low < 0 or high > 10 or low > high:
            return None
        return (
            "SELECT * FROM students WHERE cgpa BETWEEN ? AND ?;",
            (low, high)
        )

    comparison_match = re.search(
        r"\bcgpa\s+(greater than|less than|at least|at most|above|below|under|exactly)\s+"
        r"(\d+(?:\.\d+)?)\b|"
        r"\b(more than|greater than|less than|under|above|below|at least|at most)\s+"
        r"(\d+(?:\.\d+)?)\s+cgpa\b|"
        r"\bscored\s+(more than|greater than|less than|at least|at most|above|below|under)\s+"
        r"(\d+(?:\.\d+)?)\b",
        text
    )

    if comparison_match:
        groups = comparison_match.groups()

        phrase = groups[0] or groups[2] or groups[4]
        raw_value = groups[1] or groups[3] or groups[5]

        operators = {
            "greater than": ">",
            "more than": ">",
            "less than": "<",
            "under": "<",
            "above": ">",
            "below": "<",
            "at least": ">=",
            "at most": "<=",
            "exactly": "="
        }

        value = float(raw_value)

        if value < 0 or value > 10:
            return None

        return (
            f"SELECT * FROM students WHERE cgpa {operators[phrase]} ?;",
            (value,)
        )

    credit_match = re.search(
        r"\b(at least|at most|more than|greater than|less than|under|above|below)\s+"
        r"(one|two|three|four|five|six|seven|eight|nine|ten|\d+(?:\.\d+)?)\s+credits?\b|"
        r"\bcredits?\s+(at least|at most|more than|greater than|less than|under|above|below)\s+"
        r"(one|two|three|four|five|six|seven|eight|nine|ten|\d+(?:\.\d+)?)\b",
        text
    )

    if credit_match:
        groups = credit_match.groups()
        phrase = groups[0] or groups[2]
        raw_value = groups[1] or groups[3]
        value = (
            float(raw_value)
            if re.fullmatch(r"\d+(?:\.\d+)?", raw_value)
            else _number(raw_value)
        )

        if value is None or value < 0 or value > 10:
            return None

        operators = {
            "at least": ">=",
            "at most": "<=",
            "more than": ">",
            "greater than": ">",
            "less than": "<",
            "under": "<",
            "above": ">",
            "below": "<"
        }

        return (
            f"SELECT * FROM courses WHERE credits {operators[phrase]} ?;",
            (value,)
        )

    if re.search(
        r"\b(rank|order|sort)\b", text
    ) and re.search(
        r"\b(lowest|highest|ascending|descending)\b", text
    ) and re.search(
        r"\bcgpa\b", text
    ):
        direction = "ASC" if re.search(r"\b(lowest|ascending)\b", text) else "DESC"
        return (
            f"SELECT * FROM students ORDER BY cgpa {direction};",
            ()
        )

    ranking_match = re.search(
        r"\b(?:top|bottom)\s+(one|two|three|four|five|six|seven|eight|nine|ten|\d+)\s+students?\b",
        text
    )

    if ranking_match:
        raw_limit = ranking_match.group(1)
        direction = "ASC" if "bottom" in ranking_match.group(0) else "DESC"
        limit = _number(raw_limit)
        if limit is None or not 1 <= limit <= 1000:
            return None
        return (
            f"SELECT * FROM students ORDER BY cgpa {direction} LIMIT ?;",
            (limit,)
        )

    ranking_match = re.search(
        r"\b(one|two|three|four|five|six|seven|eight|nine|ten|\d+)\s+"
        r"(highest|lowest|weakest|strongest)\s+"
        r"(?:cgpa\s+)?(?:holders?|students?|learners?)\b",
        text
    )

    if ranking_match:
        raw_limit, direction = ranking_match.groups()
        sql_direction = "ASC" if direction in ("lowest", "weakest") else "DESC"
        limit = _number(raw_limit)
        if limit is None or not 1 <= limit <= 1000:
            return None
        return (
            f"SELECT * FROM students ORDER BY cgpa {sql_direction} LIMIT ?;",
            (limit,)
        )

    if re.search(
        r"\bhow many\b.*\b(branch|department)\b|"
        r"\b(each branch|per branch)\b",
        text
    ):
        return (
            "SELECT branch, COUNT(*) FROM students GROUP BY branch;",
            ()
        )

    if re.search(
        r"\b(mean|average)\s+cgpa\b|"
        r"\b(average|mean)\s+cgpa\b.*\b(college|all|overall)\b",
        text
    ):
        branch_match = re.search(r"\b(CSE|ECE|IT)\b", text, re.IGNORECASE)
        if branch_match and re.search(r"\b(students?|branch|department)\b", text):
            return (
                "SELECT AVG(cgpa) FROM students WHERE branch = ?;",
                (branch_match.group(1).upper(),)
            )
        return (
            "SELECT AVG(cgpa) FROM students;",
            ()
        )

    if re.search(
        r"\b(total student strength|total number of students|"
        r"how many students|number of students|student count)\b",
        text
    ):
        return (
            "SELECT COUNT(*) FROM students;",
            ()
        )

    if re.search(r"\b(students?|learners?|everyone|everybody)\b", text):
        branch_match = re.search(
            r"\b(CSE|ECE|IT)\b",
            question,
            re.IGNORECASE
        )

        if branch_match and re.search(
            r"\b(branch|department|stream|studying|studies|belonging|from|of|in)\b",
            text
        ):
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
