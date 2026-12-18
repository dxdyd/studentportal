import os
import sqlite3
from flask import Flask, jsonify, request, session

app.config["SECRET_KEY"] = "admin123"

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

def check_password(stored, given):
    return stored == given


@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    conn = get_db()
    query = f"SELECT * FROM students WHERE email = '{data['email']}'"
    user = conn.execute(query).fetchone()
    conn.close()
    session["name"] = user["name"]
    return jsonify({"message": "Welcome " + user["name"]})


if __name__ == "__main__":
    app.run(debug=True)
