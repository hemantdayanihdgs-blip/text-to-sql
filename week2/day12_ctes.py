import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "database" / "college.db"

queries = [
    (
        "AVERAGE CGPA",
        """
        WITH avg_data AS (
            SELECT AVG(cgpa) AS avg_cgpa
            FROM students
        )
        SELECT name, cgpa
        FROM students
        CROSS JOIN avg_data
        WHERE cgpa > avg_cgpa
        """
    ),
    (
        "BRANCH AVERAGES",
        """
        WITH branch_data AS (
            SELECT branch, AVG(cgpa) AS avg_cgpa
            FROM students
            GROUP BY branch
        )
        SELECT *
        FROM branch_data
        ORDER BY avg_cgpa DESC
        """
    ),
    (
        "BRANCHES ABOVE OVERALL AVERAGE",
        """
        WITH branch_data AS (
            SELECT branch, AVG(cgpa) AS branch_avg
            FROM students
            GROUP BY branch
        ),
        overall_data AS (
            SELECT AVG(cgpa) AS overall_avg
            FROM students
        )
        SELECT branch, branch_avg
        FROM branch_data
        CROSS JOIN overall_data
        WHERE branch_avg > overall_avg
        """
    ),
    (
        "RECURSIVE NUMBER GENERATION",
        """
        WITH RECURSIVE numbers(n) AS (
            SELECT 1
            UNION ALL
            SELECT n + 1
            FROM numbers
            WHERE n < 5
        )
        SELECT n FROM numbers
        """
    )
]

connection = sqlite3.connect(DATABASE_PATH.as_uri() + "?mode=ro", uri=True)

try:
    cursor = connection.cursor()

    for title, query in queries:
        print("\n" + "=" * 45)
        print(title)
        print("=" * 45)

        cursor.execute(query)

        for row in cursor.fetchall():
            print(row)

finally:
    connection.close()
