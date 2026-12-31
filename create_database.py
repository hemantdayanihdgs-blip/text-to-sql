import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_DIR = BASE_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "college.db"

DATABASE_DIR.mkdir(parents=True, exist_ok=True)

connection = sqlite3.connect(DATABASE_PATH)
cursor = connection.cursor()
cursor.execute("PRAGMA foreign_keys = ON")

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    branch TEXT NOT NULL,
    year INTEGER,
    cgpa REAL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS faculty (
    faculty_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT,
    experience INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses (
    course_id INTEGER PRIMARY KEY,
    course_name TEXT NOT NULL,
    credits INTEGER,
    faculty_id INTEGER,
    FOREIGN KEY (faculty_id) REFERENCES faculty(faculty_id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS enrollments (
    enrollment_id INTEGER PRIMARY KEY,
    student_id INTEGER,
    course_id INTEGER,
    semester INTEGER,
    grade TEXT,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
)
""")

for table in ["enrollments", "courses", "faculty", "students"]:
    cursor.execute(f"DELETE FROM {table}")

students = [
    (101, "Aarav", "CSE", 2, 8.5),
    (102, "Diya", "ECE", 3, 9.1),
    (103, "Rahul", "CSE", 2, 7.8),
    (104, "Meera", "IT", 4, 8.9),
    (105, "Arjun", "CSE", 3, 9.3),
    (106, "Ananya", "ECE", 2, 8.2),
    (107, "Karan", "IT", 3, 7.5),
    (108, "Priya", "CSE", 4, 9.5),
    (109, "Rohan", "ECE", 2, 8.7),
    (110, "Sneha", "IT", 3, 9.0),
    (111, "Kabir", "ECE", 2, 8.1)
]

faculty = [
    (201, "Dr Sharma", "CSE", 12),
    (202, "Dr Mehta", "ECE", 8),
    (203, "Dr Rao", "IT", 10),
    (204, "Dr Kapoor", "CSE", 15)
]

courses = [
    (301, "Database Management Systems", 4, 201),
    (302, "Computer Networks", 3, 201),
    (303, "Digital Electronics", 4, 202),
    (304, "Python Programming", 3, 203),
    (305, "Data Structures", 4, 204),
    (306, "Operating Systems", 4, 204),
    (307, "Unused Elective", 3, 203)
]

enrollments = [
    (1, 101, 301, 3, "A"),
    (2, 101, 302, 3, "B"),
    (3, 102, 303, 5, "A"),
    (4, 103, 301, 3, "B"),
    (5, 104, 304, 7, "A"),
    (6, 105, 301, 5, "A"),
    (7, 106, 303, 3, "B"),
    (8, 107, 304, 5, "C"),
    (9, 108, 305, 7, "A"),
    (10, 109, 306, 3, "B"),
    (11, 110, 301, 5, "A"),
    (12, 102, 306, 5, "A"),
    (13, 103, 305, 3, "B"),
    (14, 105, 306, 5, "A"),
    (15, 108, 302, 7, "A")
]

cursor.executemany("INSERT INTO students VALUES (?, ?, ?, ?, ?)", students)
cursor.executemany("INSERT INTO faculty VALUES (?, ?, ?, ?)", faculty)
cursor.executemany("INSERT INTO courses VALUES (?, ?, ?, ?)", courses)
cursor.executemany("INSERT INTO enrollments VALUES (?, ?, ?, ?, ?)", enrollments)

connection.commit()

print("DATABASE READY")

for table in ["students", "faculty", "courses", "enrollments"]:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    print(f"{table}: {cursor.fetchone()[0]} records")

connection.close()
print("DATABASE CONNECTION CLOSED")
