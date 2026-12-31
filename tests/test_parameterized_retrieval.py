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
                generated = generate_sql(question)
                self.assertIsNotNone(generated)
                sql, params = generated
                self.assertIn(f"cgpa {operator} ?", sql)
                self.assertEqual(params, (value,))

    def test_range_parameters(self):
        generated = generate_sql("Find students whose CGPA between 7.2 and 8.6")
        self.assertEqual(
            generated,
            ("SELECT * FROM students WHERE cgpa BETWEEN ? AND ?;", (7.2, 8.6))
        )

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

    def test_branch_average_keeps_branch_filter(self):
        self.assertEqual(
            generate_sql("Show the average CGPA of CSE students"),
            ("SELECT AVG(cgpa) FROM students WHERE branch = ?;", ("CSE",))
        )

    def test_overall_average_and_count(self):
        self.assertEqual(
            generate_sql("Show the average CGPA"),
            ("SELECT AVG(cgpa) FROM students;", ())
        )
        self.assertEqual(
            generate_sql("How many students are there"),
            ("SELECT COUNT(*) FROM students;", ())
        )

    def test_decimal_credit_comparison_uses_numeric_parameter(self):
        self.assertEqual(
            generate_sql("Show courses with more than 3.5 credits"),
            ("SELECT * FROM courses WHERE credits > ?;", (3.5,))
        )

    def test_unsupported_and_unsafe_requests_are_rejected(self):
        questions = [
            "Delete all students",
            "Show the salary of all students",
            "Predict next year's CGPA",
            "Show the address of every student",
            "Find students with CGPA greater than 8.5 and show their phone number",
            "Wipe the student records",
            "Erase all courses",
            "Change student passwords",
            "Show student fees",
            "Find the location of every student",
            "Show students not in CSE",
            "Exclude students with CGPA above 8.5",
            "Show students except those in ECE"
        ]
        for question in questions:
            with self.subTest(question=question):
                self.assertIsNone(generate_sql(question))

    def test_compound_conditions_are_rejected(self):
        questions = [
            "Show IT students with CGPA above 8.5",
            "Find CSE students with CGPA below 7.5",
            "Show the top 5 ECE students by CGPA",
            "Show Year 3 students with CGPA above 8",
            "Show students with CGPA above 7 and below 9",
            "Show students with CGPA above 8 and branch CSE",
            "Show students without CGPA above 8",
            "Show hostel room of students with CGPA above 8",
            "How many students have CGPA above 8",
            "Average CGPA of students above 8"
        ]
        for question in questions:
            with self.subTest(question=question):
                self.assertIsNone(generate_sql(question))

    def test_extremely_large_ranking_limit_is_rejected(self):
        self.assertIsNone(
            generate_sql("Show the top 99999999999999999999 students")
        )

    def test_extra_text_is_not_silently_ignored(self):
        questions = [
            "Show students from the CSE department and their CGPA",
            "Please show students from the CSE department",
            "Show students from the CSE department sorted by CGPA",
            "Show all students who scored above 8",
            "List students in CSE",
            "Show all students and courses"
        ]
        for question in questions:
            with self.subTest(question=question):
                self.assertIsNone(generate_sql(question))


if __name__ == "__main__":
    unittest.main()
