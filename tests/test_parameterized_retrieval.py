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


    def test_negation_is_rejected(self):
        questions = [
            "Show students not in CSE",
            "Exclude students with CGPA above 8.5",
            "Show students except those in ECE"
        ]
        for question in questions:
            with self.subTest(question=question):
                self.assertIsNone(generate_sql(question))

    def test_combined_branch_and_cgpa_conditions_are_rejected(self):
        questions = [
            "Show IT students with CGPA above 8.5",
            "Find CSE students with CGPA below 7.5",
            "Show the top 5 ECE students by CGPA"
        ]
        for question in questions:
            with self.subTest(question=question):
                self.assertIsNone(generate_sql(question))

    def test_expanded_unsafe_requests_are_rejected(self):
        questions = [
            "Wipe the student records",
            "Erase all courses",
            "Change student passwords",
            "Show student fees",
            "Find the location of every student"
        ]
        for question in questions:
            with self.subTest(question=question):
                self.assertIsNone(generate_sql(question))


    def test_extremely_large_ranking_limit_is_rejected(self):
        self.assertIsNone(
            generate_sql("Show the top 99999999999999999999 students")
        )

    def test_decimal_credit_comparison_uses_numeric_parameter(self):
        sql, parameters = generate_sql("Show courses with more than 3.5 credits")
        self.assertIn("credits > ?", sql)
        self.assertEqual(parameters, (3.5,))

    def test_branch_average_keeps_branch_filter(self):
        self.assertEqual(
            generate_sql("Show the average CGPA of CSE students"),
            ("SELECT AVG(cgpa) FROM students WHERE branch = ?;", ("CSE",))
        )


if __name__ == "__main__":
    unittest.main()
