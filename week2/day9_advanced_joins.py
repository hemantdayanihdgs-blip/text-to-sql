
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
    "LEFT JOIN": """
        SELECT s.student_id, s.name, e.enrollment_id
        FROM students s
        LEFT JOIN enrollments e
        ON s.student_id = e.student_id
    """,

    "Students Without Enrollments": """
        SELECT s.student_id, s.name
        FROM students s
        LEFT JOIN enrollments e
        ON s.student_id = e.student_id
        WHERE e.student_id IS NULL
    """,

    "RIGHT JOIN Equivalent Using LEFT JOIN": """
        SELECT s.name, e.enrollment_id
        FROM enrollments e
        LEFT JOIN students s
        ON e.student_id = s.student_id
    """,

    "FULL OUTER JOIN": """
        SELECT s.student_id, s.name, e.enrollment_id
        FROM students s
        FULL OUTER JOIN enrollments e
        ON s.student_id = e.student_id
    """,

    "CROSS JOIN": """
        SELECT s.name, c.course_name
        FROM students s
        CROSS JOIN courses c
        LIMIT 20
    """,

    "COALESCE Example": """
        SELECT s.name,
        COALESCE(e.grade, 'No Grade') AS grade
        FROM students s
        LEFT JOIN enrollments e
        ON s.student_id = e.student_id
    """
}

connection = sqlite3.connect(
    DATABASE_PATH.as_uri() + "?mode=ro",
    uri=True
)

try:
    cursor = connection.cursor()

    print("SQLite version:", sqlite3.sqlite_version)

    for title, query in queries.items():
        if title == "FULL OUTER JOIN" and sqlite3.sqlite_version_info < (3, 39, 0):
            print("\nFULL OUTER JOIN is not supported by this SQLite version.")
            continue

        print("\n" + "=" * 60)
        print(title)
        print("=" * 60)

        cursor.execute(query)

        columns = [description[0] for description in cursor.description]
        rows = cursor.fetchall()

        display_results(columns, rows)

finally:
    connection.close()
