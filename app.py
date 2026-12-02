"""Flask application for the Student Management System."""

import asyncio
import time

from flask import Flask, jsonify, render_template, request

from services import (
    StudentService,
    run_sequential,
    run_threaded,
    run_async
)

app = Flask(__name__)

student_service = StudentService()


@app.route("/")
def home():
    """Display the student management page."""

    return render_template("index.html")


@app.route("/students", methods=["GET", "POST"])
def students():
    """Get all students or create a student."""

    if request.method == "GET":
        return jsonify(student_service.get_all_students()), 200

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "A JSON object is required."}), 400

    if "name" not in data or "mark" not in data:
        return jsonify({
            "error": "Name and mark are required."
        }), 400

    try:
        student = student_service.create_student(
            data["name"],
            data["mark"]
        )

        return jsonify(student), 201

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


@app.route("/students/<int:student_id>", methods=["PUT", "DELETE"])
def student_detail(student_id):
    """Update or delete a student."""

    if request.method == "PUT":
        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "A JSON object is required."}), 400

        if "name" not in data or "mark" not in data:
            return jsonify({
                "error": "Name and mark are required."
            }), 400

        try:
            student = student_service.update_student(
                student_id,
                data["name"],
                data["mark"]
            )

            return jsonify(student), 200

        except KeyError as error:
            return jsonify({"error": str(error.args[0])}), 404

        except ValueError as error:
            return jsonify({"error": str(error)}), 400

    try:
        student_service.delete_student(student_id)

        return jsonify({
            "message": "Student deleted successfully."
        }), 200

    except KeyError as error:
        return jsonify({"error": str(error.args[0])}), 404


@app.route("/process", methods=["GET"])
def process_jobs():
    """Run jobs using the selected processing mode."""

    mode = request.args.get("mode", "sequential").lower()

    start_time = time.perf_counter()

    if mode == "sequential":
        results = run_sequential()

    elif mode == "threaded":
        results = run_threaded()

    elif mode == "asyncio":
        results = asyncio.run(run_async())

    else:
        return jsonify({
            "error": "Invalid mode. Use sequential, threaded or asyncio."
        }), 400

    elapsed_time = round(time.perf_counter() - start_time, 3)

    return jsonify({
        "mode": mode,
        "jobs_completed": len(results),
        "elapsed_seconds": elapsed_time,
        "results": results
    }), 200


if __name__ == "__main__":
    app.run(debug=True)