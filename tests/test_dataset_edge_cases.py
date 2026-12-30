import json
import sqlite3
import unittest
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "data" / "text_to_sql_dataset.json"

class DatasetEdgeCaseTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(DATASET_PATH, "r", encoding="utf-8") as file:
            cls.dataset = {item["id"]: item for item in json.load(file)}

    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        self.connection.executescript("""
        CREATE TABLE students (
            student_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            branch TEXT NOT NULL,
            year INTEGER,
            cgpa REAL
        );
        CREATE TABLE faculty (
            faculty_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT,
            experience INTEGER
        );
        CREATE TABLE courses (
            course_id INTEGER PRIMARY KEY,
            course_name TEXT NOT NULL,
            credits INTEGER,
            faculty_id INTEGER
        );
        CREATE TABLE enrollments (
            enrollment_id INTEGER PRIMARY KEY,
            student_id INTEGER,
            course_id INTEGER,
            semester INTEGER,
            grade TEXT
        );
        INSERT INTO students VALUES (1, 'Enrolled Student', 'CSE', 2, 8.5);
        INSERT INTO students VALUES (2, 'Unenrolled Student', 'ECE', 3, 9.0);
        INSERT INTO faculty VALUES (10, 'Faculty One', 'CSE', 12);
        INSERT INTO courses VALUES (100, 'Enrolled Course', 4, 10);
        INSERT INTO courses VALUES (200, 'Empty Course', 3, 10);
        INSERT INTO enrollments VALUES (1, 1, 100, 3, 'A');
        """)

    def tearDown(self):
        self.connection.close()

    def test_unenrolled_student_query_finds_edge_case(self):
        rows = self.connection.execute(self.dataset[25]["sql"]).fetchall()
        self.assertEqual(rows, [("Unenrolled Student",)])

    def test_empty_course_query_finds_edge_case(self):
        rows = self.connection.execute(self.dataset[30]["sql"]).fetchall()
        self.assertEqual(rows, [("Empty Course",)])

    def test_enrollment_question_wording_is_explicit(self):
        self.assertIn("students who are enrolled", self.dataset[22]["question"].lower())
        self.assertIn("for each enrollment", self.dataset[28]["question"].lower())

    def test_dataset_46_is_not_duplicate_of_39(self):
        self.assertNotEqual(
            self.dataset[39]["sql"].strip().lower(),
            self.dataset[46]["sql"].strip().lower()
        )

if __name__ == "__main__":
    unittest.main()
