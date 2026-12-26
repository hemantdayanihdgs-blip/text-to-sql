"""verify the query works or no"""

import sqlite3

connection = sqlite3.connect("database/college.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM students")

students = cursor.fetchall()

print("ALL STUDENTS")

for student in students:
    print(student)

print("\nSTUDENTS FROM IT DEPT")

cursor.execute("""
SELECT name, cgpa
FROM students
WHERE branch='CSE' AND cgpa > 8.0
ORDER BY cgpa DESC
LIMIT 2
""")

for row in cursor.fetchall():
    print(row)

connection.close()
