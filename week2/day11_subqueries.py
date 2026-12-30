
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "database" / "college.db"

def display_results(columns, rows):
    if not rows:
        print("No results found.")
        return

    widths = []

    for i in range(len(columns)):
        column_width = len(str(columns[i]))
        data_width = max(len(str(row[i])) for row in rows)
        widths.append(max(column_width, data_width))

    header = " | ".join(
        f"{columns[i]:<{widths[i]}}"
        for i in range(len(columns))
    )

    separator = "-+-".join("-" * width for width in widths)

    print(header)
    print(separator)

    for row in rows:
        print(" | ".join(
            f"{str(row[i]):<{widths[i]}}"
            for i in range(len(columns))
        ))

queries = {
    "Students Above Average CGPA": """
        SELECT name, cgpa
        FROM students
        WHERE cgpa > (
            SELECT AVG(cgpa)
            FROM students
        )
    """,

    "Students With Highest CGPA": """
        SELECT name, cgpa
        FROM students
        WHERE cgpa = (
            SELECT MAX(cgpa)
            FROM students
        )
    """,

    "Students With Enrollments": """
        SELECT name
        FROM students s
        WHERE EXISTS (
            SELECT 1
            FROM enrollments e
            WHERE e.student_id = s.student_id
        )
    """,

    "Students Without Enrollments": """
        SELECT name
        FROM students s
        WHERE NOT EXISTS (
            SELECT 1
            FROM enrollments e
            WHERE e.student_id = s.student_id
        )
    """,

    "Courses Above Average Credits": """
        SELECT course_name, credits
        FROM courses
        WHERE credits > (
            SELECT AVG(credits)
            FROM courses
        )
    """,

    "Students Above Branch Average": """
        SELECT s1.name, s1.branch, s1.cgpa
        FROM students s1
        WHERE s1.cgpa > (
            SELECT AVG(s2.cgpa)
            FROM students s2
            WHERE s2.branch = s1.branch
        )
    """,

    "Branches Above Overall Average": """
        SELECT branch, AVG(cgpa) AS average_cgpa
        FROM students
        GROUP BY branch
        HAVING AVG(cgpa) > (
            SELECT AVG(cgpa)
            FROM students
        )
    """,

    "Faculty Teaching Courses": """
        SELECT f.name
        FROM faculty f
        WHERE EXISTS (
            SELECT 1
            FROM courses c
            WHERE c.faculty_id = f.faculty_id
        )
    """
}

connection = sqlite3.connect(
    DATABASE_PATH.as_uri() + "?mode=ro",
    uri=True
)

try:
    cursor = connection.cursor()

    for title, query in queries.items():
        print("\n" + "=" * 60)
        print(title)
        print("=" * 60)

        cursor.execute(query)

        columns = [description[0] for description in cursor.description]
        rows = cursor.fetchall()

        display_results(columns, rows)

except sqlite3.Error as error:
    print("Database error:", error)

finally:
    connection.close()
