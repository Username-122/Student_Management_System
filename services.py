"""Business logic for the Student Management System."""

import asyncio
import time
from concurrent.futures import ThreadPoolExecutor
from typing import Any

IO_DELAY_SECONDS = 2

GRADE_THRESHOLDS = {
    "A": 90,
    "B": 80,
    "C": 70,
    "D": 60
}

PROCESSING_JOBS = ["save", "grade", "report", "notification"]

JOB_SNAPSHOT = {
    "student": {
        "id": 101,
        "name": "Sample Student",
        "mark": 85
    },
    "report_title": "Student Performance Report",
    "notification_to": "student@example.com"
}


def calculate_grade(mark: int) -> str:
    """Calculate a student's grade from their marks."""

    if isinstance(mark, bool) or not isinstance(mark, int):
        raise ValueError("Marks must be an integer.")

    if mark < 0 or mark > 100:
        raise ValueError("Marks must be between 0 and 100.")

    for grade, minimum_mark in GRADE_THRESHOLDS.items():
        if mark >= minimum_mark:
            return grade

    return "F"


class StudentService:
    """Manage student records."""

    def __init__(self):
        self.students: dict[int, dict[str, Any]] = {}
        self.next_id = 1

    def create_student(self, name: str, mark: int) -> dict:
        """Create a new student record."""

        name = name.strip()

        if not name:
            raise ValueError("Student name is required.")

        grade = calculate_grade(mark)

        student = {
            "id": self.next_id,
            "name": name,
            "mark": mark,
            "grade": grade
        }

        self.students[self.next_id] = student
        self.next_id += 1

        return student

    def get_all_students(self) -> list:
        """Return all student records."""

        return list(self.students.values())

    def get_student(self, student_id: int) -> dict:
        """Return one student record."""

        if student_id not in self.students:
            raise KeyError("Student not found.")

        return self.students[student_id]

    def update_student(
        self, student_id: int, name: str, mark: int
    ) -> dict:
        """Update an existing student record."""

        if student_id not in self.students:
            raise KeyError("Student not found.")

        name = name.strip()

        if not name:
            raise ValueError("Student name is required.")

        grade = calculate_grade(mark)

        student = {
            "id": student_id,
            "name": name,
            "mark": mark,
            "grade": grade
        }

        self.students[student_id] = student

        return student

    def delete_student(self, student_id: int) -> None:
        """Delete a student record."""

        if student_id not in self.students:
            raise KeyError("Student not found.")

        del self.students[student_id]


def _run_job(job_name: str) -> dict:
    """Run one simulated blocking I/O job."""

    time.sleep(IO_DELAY_SECONDS)

    student = JOB_SNAPSHOT["student"]

    actions = {
        "save": f"Saved sample record for {student['name']}",
        "grade": f"Calculated grade {calculate_grade(student['mark'])}",
        "report": f"Prepared {JOB_SNAPSHOT['report_title']}",
        "notification": (
            f"Notification prepared for "
            f"{JOB_SNAPSHOT['notification_to']}"
        )
    }

    return {
        "job": job_name,
        "result": actions[job_name]
    }


def run_sequential() -> list:
    """Run all jobs one after another."""

    return [_run_job(job) for job in PROCESSING_JOBS]


def run_threaded() -> list:
    """Run all jobs using multiple threads."""

    with ThreadPoolExecutor(max_workers=4) as executor:
        return list(executor.map(_run_job, PROCESSING_JOBS))


async def _async_job(job_name: str) -> dict:
    """Run one simulated asynchronous I/O job."""

    await asyncio.sleep(IO_DELAY_SECONDS)

    student = JOB_SNAPSHOT["student"]

    actions = {
        "save": f"Saved sample record for {student['name']}",
        "grade": f"Calculated grade {calculate_grade(student['mark'])}",
        "report": f"Prepared {JOB_SNAPSHOT['report_title']}",
        "notification": (
            f"Notification prepared for "
            f"{JOB_SNAPSHOT['notification_to']}"
        )
    }

    return {
        "job": job_name,
        "result": actions[job_name]
    }


async def run_async() -> list:
    """Run all jobs concurrently using asyncio."""

    tasks = [_async_job(job) for job in PROCESSING_JOBS]

    return await asyncio.gather(*tasks)