
import sqlite3

connection = sqlite3.connect("database/college.db")
cursor = connection.cursor()

queries = [
    (
        "STUDENT RANKING",
        """
        SELECT name, cgpa,
        RANK() OVER (ORDER BY cgpa DESC) AS student_rank
        FROM students
        """
    ),
    (
        "BRANCH RANKING",
        """
        SELECT name, branch, cgpa,
        DENSE_RANK() OVER (
            PARTITION BY branch
            ORDER BY cgpa DESC
        ) AS branch_rank
        FROM students
        """
    ),
    (
        "BRANCH AVERAGE",
        """
        SELECT name, branch, cgpa,
        AVG(cgpa) OVER (
            PARTITION BY branch
        ) AS branch_average
        FROM students
        """
    ),
    (
        "PREVIOUS STUDENT CGPA",
        """
        SELECT name, cgpa,
        LAG(cgpa) OVER (
            ORDER BY student_id
        ) AS previous_cgpa
        FROM students
        """
    ),
    (
        "RUNNING CGPA TOTAL",
        """
        SELECT name, cgpa,
        SUM(cgpa) OVER (
            ORDER BY student_id
        ) AS running_total
        FROM students
        """
    )
]

for title, query in queries:
    print("\n" + "=" * 45)
    print(title)
    print("=" * 45)

    cursor.execute(query)

    for row in cursor.fetchall():
        print(row)

connection.close()
