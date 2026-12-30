from db import get_readonly_connection

connection = get_readonly_connection()
cursor = connection.cursor()

cursor.execute("SELECT * FROM students")
students = cursor.fetchall()

print("ALL STUDENTS")
for student in students:
    print(student)

print("\nSTUDENTS FROM CSE WITH CGPA ABOVE 8.0")
cursor.execute("""
SELECT name, cgpa
FROM students
WHERE branch = 'CSE' AND cgpa > 8.0
ORDER BY cgpa DESC
LIMIT 2
""")

for row in cursor.fetchall():
    print(row)

connection.close()
