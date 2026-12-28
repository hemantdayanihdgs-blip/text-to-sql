import sqlite3

connection = sqlite3.connect("database/college.db")
cursor = connection.cursor()

queries = [
    (
        "AVERAGE CGPA",
        """
        WITH avg_data AS (
            SELECT AVG(cgpa) AS avg_cgpa
            FROM students
        )
        SELECT name, cgpa
        FROM students, avg_data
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
        FROM branch_data, overall_data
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

for title, query in queries:
    print("\\n" + "=" * 45)
    print(title)
    print("=" * 45)

    cursor.execute(query)

    for row in cursor.fetchall():
        print(row)

connection.close()