import os
import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "")
DB_PATH = "students.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/students", methods=["GET"])
def list_students():
    """Return all students."""
    conn = get_db()
    rows = conn.execute("SELECT id, name, email FROM students").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    """Return a single student by id."""
    conn = get_db()
    row = conn.execute(
        "SELECT id, name, email FROM students WHERE id = ?", (student_id,)
    ).fetchone()
    conn.close()
    if row is None:
        return jsonify({"error": "student not found"}), 404
    return jsonify(dict(row))


if __name__ == "__main__":
    app.run(debug=True)
