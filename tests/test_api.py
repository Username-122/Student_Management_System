import unittest

from app import app, student_service


class StudentAPITests(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

        student_service.students.clear()
        student_service.next_id = 1

    def test_get_students(self):
        response = self.client.get("/students")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, [])

    def test_post_student(self):
        response = self.client.post(
            "/students",
            json={"name": "Ali", "mark": 85}
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json["grade"], "B")

    def test_put_student(self):
        created = self.client.post(
            "/students",
            json={"name": "Ali", "mark": 85}
        )

        student_id = created.json["id"]

        response = self.client.put(
            f"/students/{student_id}",
            json={"name": "Ali Khan", "mark": 90}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["name"], "Ali Khan")
        self.assertEqual(response.json["grade"], "A")

    def test_delete_student(self):
        created = self.client.post(
            "/students",
            json={"name": "Ali", "mark": 85}
        )

        student_id = created.json["id"]

        response = self.client.delete(
            f"/students/{student_id}"
        )

        self.assertEqual(response.status_code, 200)

    def test_invalid_marks(self):
        response = self.client.post(
            "/students",
            json={"name": "Ali", "mark": 120}
        )

        self.assertEqual(response.status_code, 400)

    def test_student_not_found(self):
        response = self.client.delete("/students/999")

        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()