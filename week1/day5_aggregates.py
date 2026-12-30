
import sqlite3

connection = sqlite3.connect("database/college.db")
cursor = connection.cursor()

def run_query(title, query):
    print("\n" + "=" * 55)
    print(title)
    print("=" * 55)

    cursor.execute(query)

    results = cursor.fetchall()

    for row in results:
        print(row)

run_query(
    "QUERY 1: TOTAL NUMBER OF STUDENTS",
    """
    SELECT COUNT(*)
    FROM students
    """
)

run_query(
    "QUERY 2: AVERAGE CGPA OF ALL STUDENTS",
    """
    SELECT AVG(cgpa)
    FROM students
    """
)

run_query(
    "QUERY 3: HIGHEST AND LOWEST CGPA",
    """
    SELECT MAX(cgpa), MIN(cgpa)
    FROM students
    """
)

run_query(
    "QUERY 4: NUMBER OF STUDENTS IN EACH BRANCH",
    """
    SELECT branch, COUNT(*)
    FROM students
    GROUP BY branch
    """
)

run_query(
    "QUERY 5: AVERAGE CGPA OF EACH BRANCH",
    """
    SELECT branch, AVG(cgpa)
    FROM students
    GROUP BY branch
    """
)

run_query(
    "QUERY 6: BRANCH STATISTICS",
    """
    SELECT
        branch,
        COUNT(*) AS total_students,
        AVG(cgpa) AS average_cgpa,
        MAX(cgpa) AS highest_cgpa,
        MIN(cgpa) AS lowest_cgpa
    FROM students
    GROUP BY branch
    """
)

run_query(
    "QUERY 7: BRANCHES WITH MORE THAN 2 STUDENTS",
    """
    SELECT branch, COUNT(*)
    FROM students
    GROUP BY branch
    HAVING COUNT(*) > 2
    """
)

run_query(
    "QUERY 8: BRANCHES WITH AVERAGE CGPA ABOVE 8.5",
    """
    SELECT branch, AVG(cgpa)
    FROM students
    GROUP BY branch
    HAVING AVG(cgpa) > 8.5
    """
)

run_query(
    "QUERY 9: STUDENTS ABOVE 8.0, GROUPED BY BRANCH",
    """
    SELECT branch, COUNT(*)
    FROM students
    WHERE cgpa > 8.0
    GROUP BY branch
    """
)

run_query(
    "QUERY 10: FILTERING ROWS AND GROUPS",
    """
    SELECT branch, COUNT(*), AVG(cgpa)
    FROM students
    WHERE cgpa > 8.0
    GROUP BY branch
    HAVING COUNT(*) > 2
    ORDER BY AVG(cgpa) DESC
    """
)

connection.close()

print("\nDATABASE CONNECTION CLOSED")
