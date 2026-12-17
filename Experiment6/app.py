import os

import psycopg2
from flask import Flask, redirect, render_template_string, request

app = Flask(__name__)


def get_conn():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
    )


def init_db():
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(
            "CREATE TABLE IF NOT EXISTS students ("
            "id SERIAL PRIMARY KEY, name TEXT NOT NULL, department TEXT NOT NULL)"
        )


FORM = """
<h1>Student Management System</h1>
<form method="post" action="/add">
  <p>Name: <input name="name" required></p>
  <p>Department: <input name="department" required></p>
  <button>Add Student</button>
</form>
<p><a href="/students">View Students</a></p>
"""

LIST = """
<h1>Students</h1>
<table border="1">
  <tr><th>ID</th><th>Name</th><th>Department</th></tr>
  {% for s in students %}<tr><td>{{ s[0] }}</td><td>{{ s[1] }}</td><td>{{ s[2] }}</td></tr>{% endfor %}
</table>
<p><a href="/">Back</a></p>
"""


@app.route("/")
def home():
    return render_template_string(FORM)


@app.route("/add", methods=["POST"])
def add():
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute(
            "INSERT INTO students (name, department) VALUES (%s, %s)",
            (request.form["name"], request.form["department"]),
        )
    return redirect("/students")


@app.route("/students")
def students():
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("SELECT id, name, department FROM students ORDER BY id")
        rows = cur.fetchall()
    return render_template_string(LIST, students=rows)


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
