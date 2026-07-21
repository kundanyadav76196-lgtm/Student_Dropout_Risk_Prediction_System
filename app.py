from flask import Flask, render_template, request, redirect, url_for, session, flash

from risk import calculate_risk

app = Flask(__name__)
app.secret_key = "student_dropout_secret"

# -----------------------------
# Database Connection
# -----------------------------
def get_connection():
    return mysql.connector.connect( # type: ignore
        host="localhost",
        user="root",
        password="",
        database="student_dropout"
    )

# -----------------------------
# Login
# -----------------------------
@app.route("/", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute(
            "SELECT * FROM users WHERE username=%s AND password=%s",
            (username, password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:
            session["user"] = user["username"]
            return redirect("/dashboard")

        flash("Invalid Username or Password")

    return render_template("login.html")


# -----------------------------
# Dashboard
# -----------------------------
@app.route("/dashboard")
def dashboard():

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT COUNT(*) AS total FROM students")
    total = cursor.fetchone()["total"]

    cursor.execute(
        "SELECT COUNT(*) AS high FROM risk_prediction WHERE risk_level='High'"
    )
    high = cursor.fetchone()["high"]

    cursor.execute(
        "SELECT COUNT(*) AS medium FROM risk_prediction WHERE risk_level='Medium'"
    )
    medium = cursor.fetchone()["medium"]

    cursor.execute(
        "SELECT COUNT(*) AS low FROM risk_prediction WHERE risk_level='Low'"
    )
    low = cursor.fetchone()["low"]

    conn.close()

    return render_template(
        "dashboard.html",
        total=total,
        high=high,
        medium=medium,
        low=low
    )


# -----------------------------
# Students Page
# -----------------------------
@app.route("/students")
def students():

    conn = get_connection()

    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    data = cursor.fetchall()

    conn.close()

    return render_template("students.html", students=data)


# -----------------------------
# Logout
# -----------------------------
@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# -----------------------------
# Main
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)