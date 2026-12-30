import sqlite3
import unittest
from score import compare_query_results, score_query

class QueryScorerTests(unittest.TestCase):
    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        self.connection.execute("CREATE TABLE students (student_id INTEGER, name TEXT, cgpa REAL)")
        self.connection.executemany(
            "INSERT INTO students VALUES (?, ?, ?)",
            [(1, "Aarav", 8.5), (2, "Diya", 9.1), (3, "Rahul", 7.8), (4, "Meera", 8.9)]
        )

    def tearDown(self):
        self.connection.close()

    def test_equivalent_queries_match_without_order(self):
        result = compare_query_results(self.connection, "SELECT name FROM students ORDER BY name DESC", "SELECT name FROM students ORDER BY name ASC")
        self.assertTrue(result["match"])

    def test_order_sensitive_queries_detect_order_difference(self):
        result = compare_query_results(self.connection, "SELECT name FROM students ORDER BY name DESC", "SELECT name FROM students ORDER BY name ASC", order_sensitive=True)
        self.assertFalse(result["match"])

    def test_different_filters_do_not_match(self):
        result = compare_query_results(self.connection, "SELECT name FROM students WHERE cgpa > 8.5", "SELECT name FROM students WHERE cgpa < 8.5")
        self.assertFalse(result["match"])

    def test_duplicate_rows_are_preserved(self):
        result = compare_query_results(self.connection, "SELECT branch FROM (SELECT 'CSE' AS branch UNION ALL SELECT 'CSE')", "SELECT branch FROM (SELECT 'CSE' AS branch)")
        self.assertFalse(result["match"])

    def test_invalid_sql_returns_failure(self):
        result = score_query(self.connection, "SELECT missing_column FROM students", "SELECT name FROM students")
        self.assertFalse(result["match"])
        self.assertIn("error", result)

    def test_column_count_mismatch(self):
        result = compare_query_results(self.connection, "SELECT name FROM students", "SELECT name, cgpa FROM students")
        self.assertFalse(result["match"])

    def test_delete_is_blocked_and_rows_remain(self):
        before = self.connection.execute("SELECT COUNT(*) FROM students").fetchone()[0]
        result = score_query(self.connection, "DELETE FROM students", "SELECT name FROM students")
        after = self.connection.execute("SELECT COUNT(*) FROM students").fetchone()[0]
        self.assertFalse(result["match"])
        self.assertEqual(before, after)
        self.assertEqual(after, 4)

    def test_two_empty_results_are_not_accepted_as_proof_of_match(self):
        result = compare_query_results(self.connection, "SELECT name FROM students WHERE cgpa > 20", "SELECT name FROM students WHERE cgpa < 0")
        self.assertFalse(result["match"])
        self.assertIn("no rows", result["reason"].lower())

if __name__ == "__main__":
    unittest.main()
