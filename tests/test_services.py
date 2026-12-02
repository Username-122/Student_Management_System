import unittest

from services import calculate_grade, StudentService


class GradeCalculationTests(unittest.TestCase):

    def test_normal_values(self):
        self.assertEqual(calculate_grade(95), "B")
        self.assertEqual(calculate_grade(85), "B")
        self.assertEqual(calculate_grade(75), "C")
        self.assertEqual(calculate_grade(65), "D")
        self.assertEqual(calculate_grade(40), "F")

    def test_boundary_values(self):
        self.assertEqual(calculate_grade(90), "A")
        self.assertEqual(calculate_grade(80), "B")
        self.assertEqual(calculate_grade(70), "C")
        self.assertEqual(calculate_grade(60), "D")
        self.assertEqual(calculate_grade(0), "F")
        self.assertEqual(calculate_grade(100), "A")

    def test_invalid_values(self):
        invalid_marks = [-1, 101, 50.5, "80", True]

        for mark in invalid_marks:
            with self.subTest(mark=mark):
                with self.assertRaises(ValueError):
                    calculate_grade(mark)


class StudentServiceTests(unittest.TestCase):

    def setUp(self):
        self.service = StudentService()

    def test_create_student(self):
        student = self.service.create_student("Ali", 85)

        self.assertEqual(student["id"], 1)
        self.assertEqual(student["name"], "Ali")
        self.assertEqual(student["grade"], "B")

    def test_update_student(self):
        student = self.service.create_student("Ali", 85)

        updated = self.service.update_student(
            student["id"], "Ali Khan", 90
        )

        self.assertEqual(updated["name"], "Ali Khan")
        self.assertEqual(updated["grade"], "A")

    def test_delete_student(self):
        student = self.service.create_student("Ali", 85)

        self.service.delete_student(student["id"])

        self.assertEqual(self.service.get_all_students(), [])


if __name__ == "__main__":
    unittest.main()