
import sqlite3

connection = sqlite3.connect("database/college.db")
cursor = connection.cursor()

def run_query(title, query):
    print("\n" + "=" * 50)
    print(title)
    print("=" * 50)

    cursor.execute(query)

    results = cursor.fetchall()

    for row in results:
        print(row)

run_query(
    "QUERY 1: DISPLAY ALL STUDENTS",
    """
    SELECT *
    FROM students
    """
)

run_query(
    "QUERY 2: DISPLAY STUDENT NAMES AND CGPA",
    """
    SELECT name, cgpa
    FROM students
    """
)

run_query(
    "QUERY 3: FIND CSE STUDENTS",
    """
    SELECT *
    FROM students
    WHERE branch = 'CSE'
    """
)

run_query(
    "QUERY 4: STUDENTS WITH CGPA ABOVE 8.5",
    """
    SELECT name, cgpa
    FROM students
    WHERE cgpa > 8.5
    """
)

run_query(
    "QUERY 5: STUDENTS SORTED BY CGPA",
    """
    SELECT name, cgpa
    FROM students
    ORDER BY cgpa DESC
    """
)

run_query(
    "QUERY 6: TOP 3 STUDENTS",
    """
    SELECT name, cgpa
    FROM students
    WHERE branch = 'CSE' 
    AND cgpa>=8.0
    AND cgpa<10.0
    ORDER BY cgpa DESC
    LIMIT 2
    """
)

connection.close()
