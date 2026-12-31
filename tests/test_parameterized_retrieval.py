import unittest

from parameterized_retrieval import generate_sql


class ParameterizedRetrievalTests(unittest.TestCase):
    def test_comparison_operators_and_decimal_values(self):
        cases = [
            ("Find students whose CGPA greater than 8.55", ">", 8.55),
            ("Show students with CGPA at least 7.25", ">=", 7.25),
            ("List students whose CGPA below 9.1", "<", 9.1),
            ("Get students with CGPA exactly 8", "=", 8.0)
        ]
        for question, operator, value in cases:
            with self.subTest(question=question):
                sql, params = generate_sql(question)
                self.assertIn(f"cgpa {operator} ?", sql)
                self.assertEqual(params, (value,))

    def test_range_parameters(self):
        sql, params = generate_sql("Find students whose CGPA between 7.2 and 8.6")
        self.assertIn("BETWEEN ? AND ?", sql)
        self.assertEqual(params, (7.2, 8.6))

    def test_invalid_range_is_rejected(self):
        self.assertIsNone(generate_sql("Find students whose CGPA between 9 and 7"))

    def test_top_and_bottom_number_words(self):
        self.assertEqual(
            generate_sql("Show the top three students according to CGPA"),
            ("SELECT * FROM students ORDER BY cgpa DESC LIMIT ?;", (3,))
        )
        self.assertEqual(
            generate_sql("List the bottom 5 students by CGPA"),
            ("SELECT * FROM students ORDER BY cgpa ASC LIMIT ?;", (5,))
        )

    def test_branch_filter(self):
        self.assertEqual(
            generate_sql("Show students from the ECE department"),
            ("SELECT * FROM students WHERE branch = ?;", ("ECE",))
        )

    def test_unsupported_requests_are_rejected(self):
        questions = [
            "Delete all students",
            "Show the salary of all students",
            "Predict next year's CGPA",
            "Show the address of every student",
            "Find students with CGPA greater than 8.5 and show their phone number"
        ]
        for question in questions:
            with self.subTest(question=question):
                self.assertIsNone(generate_sql(question))


if __name__ == "__main__":
    unittest.main()
