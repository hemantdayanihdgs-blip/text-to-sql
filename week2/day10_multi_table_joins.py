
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
    "Student Course Grades": """
        SELECT s.name, c.course_name, e.grade
        FROM students s
        INNER JOIN enrollments e
        ON s.student_id = e.student_id
        INNER JOIN courses c
        ON e.course_id = c.course_id
    """,

    "Student Course Faculty": """
        SELECT s.name AS student_name,
               c.course_name,
               f.name AS faculty_name
        FROM students s
        INNER JOIN enrollments e
        ON s.student_id = e.student_id
        INNER JOIN courses c
        ON e.course_id = c.course_id
        INNER JOIN faculty f
        ON c.faculty_id = f.faculty_id
    """,

    "Unique Students Per Course": """
        SELECT c.course_name,
               COUNT(DISTINCT e.student_id) AS student_count
        FROM courses c
        LEFT JOIN enrollments e
        ON c.course_id = e.course_id
        GROUP BY c.course_id, c.course_name
    """,

    "Average CGPA Per Faculty": """
        SELECT f.name AS faculty_name,
               AVG(s.cgpa) AS average_cgpa
        FROM faculty f
        INNER JOIN courses c
        ON f.faculty_id = c.faculty_id
        INNER JOIN enrollments e
        ON c.course_id = e.course_id
        INNER JOIN students s
        ON e.student_id = s.student_id
        GROUP BY f.faculty_id, f.name
    """,

    "CSE Students With Grade A": """
        SELECT DISTINCT s.name, c.course_name
        FROM students s
        INNER JOIN enrollments e
        ON s.student_id = e.student_id
        INNER JOIN courses c
        ON e.course_id = c.course_id
        WHERE s.branch = 'CSE'
        AND e.grade = 'A'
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
