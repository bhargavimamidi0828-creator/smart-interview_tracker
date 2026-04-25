from flask import Flask, render_template, request, redirect, session
import mysql.connector
from datetime import datetime, timedelta

app = Flask(__name__)
app.secret_key = "secret123"

# ------------------ DATABASE ------------------
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="bhargavi",          # change if needed
        password="0828",  # 🔴 put your MySQL password
        database="interview_tracker"
    )

# ------------------ AUTH ------------------
@app.route("/")
def home():
    return render_template("login.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        conn = get_db()
        cursor = conn.cursor()

        try:
            cursor.execute(
                "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)",
                (name, email, password)
            )
            conn.commit()
        except:
            return "Email already exists!"

        cursor.close()
        conn.close()
        return redirect("/")

    return render_template("register.html")

@app.route("/login", methods=["POST"])
def login():
    email = request.form["email"]
    password = request.form["password"]

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=%s AND password=%s",
        (email, password)
    )
    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if user:
        session["user_id"] = user[0]
        return redirect("/dashboard")

    return "Invalid login"

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ------------------ ADD PROGRESS ------------------
@app.route("/add", methods=["GET", "POST"])
def add():
    if "user_id" not in session:
        return redirect("/")

    if request.method == "POST":
        user_id = session["user_id"]
        topic = request.form["topic"]
        questions = int(request.form["questions"])
        time = int(request.form["time"])

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO progress (user_id, topic, date, questions_solved, time_spent)
            VALUES (%s, %s, CURDATE(), %s, %s)
        """, (user_id, topic, questions, time))

        conn.commit()

        cursor.close()
        conn.close()

        return redirect("/dashboard")

    return render_template("add.html")

# ------------------ STREAK ------------------
def calculate_streak(user_id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT DISTINCT date FROM progress
        WHERE user_id=%s
        ORDER BY date DESC
    """, (user_id,))
    dates = cursor.fetchall()

    cursor.close()
    conn.close()

    if not dates:
        return 0

    streak = 1
    prev_date = dates[0][0]

    for d in dates[1:]:
        curr_date = d[0]

        if (prev_date - curr_date).days == 1:
            streak += 1
            prev_date = curr_date
        else:
            break

    return streak

# ------------------ WEEKLY REPORT ------------------
def weekly_report(user_id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT SUM(questions_solved)
        FROM progress
        WHERE user_id=%s AND date >= DATE_SUB(CURDATE(), INTERVAL 7 DAY)
    """, (user_id,))
    this_week = cursor.fetchone()[0] or 0

    cursor.execute("""
        SELECT SUM(questions_solved)
        FROM progress
        WHERE user_id=%s 
        AND date BETWEEN DATE_SUB(CURDATE(), INTERVAL 14 DAY) 
        AND DATE_SUB(CURDATE(), INTERVAL 7 DAY)
    """, (user_id,))
    last_week = cursor.fetchone()[0] or 0

    cursor.close()
    conn.close()

    improvement = 0
    if last_week > 0:
        improvement = ((this_week - last_week) / last_week) * 100

    return this_week, last_week, round(improvement, 2)

# ------------------ SMART SUGGESTION ------------------
def get_suggestion(user_id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT topic, SUM(questions_solved)
        FROM progress
        WHERE user_id=%s
        GROUP BY topic
    """, (user_id,))
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    if not data:
        return "Start practicing today!"

    weak = sorted(data, key=lambda x: x[1])
    return f"Focus more on {weak[0][0]} 🔥"

# ------------------ DASHBOARD ------------------
@app.route("/dashboard")
def dashboard():
    if "user_id" not in session:
        return redirect("/")

    user_id = session["user_id"]

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT topic, SUM(questions_solved)
        FROM progress
        WHERE user_id=%s
        GROUP BY topic
    """, (user_id,))
    data = cursor.fetchall()

    cursor.close()
    conn.close()

    topics = [d[0] for d in data]
    values = [d[1] for d in data]

    streak = calculate_streak(user_id)
    this_week, last_week, improvement = weekly_report(user_id)
    suggestion = get_suggestion(user_id)

    return render_template(
        "dashboard.html",
        topics=topics,
        values=values,
        streak=streak,
        this_week=this_week,
        last_week=last_week,
        improvement=improvement,
        suggestion=suggestion
    )

# ------------------ RUN ------------------
if __name__ == "__main__":
    app.run(debug=True)