import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)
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

@app.route("/courses", methods=["GET"])
def list_courses():
    """List courses in a department."""
    dept = request.args.get("dept", "")
    conn = get_db()
    query = "SELECT id, title, dept FROM courses WHERE dept = '%s'" % dept
    rows = conn.execute(query).fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


if __name__ == "__main__":
    app.run(debug=True)
