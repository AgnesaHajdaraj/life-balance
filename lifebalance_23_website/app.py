from flask import Flask, render_template, request, redirect, url_for, jsonify
import sqlite3
from pathlib import Path
from datetime import date

app = Flask(__name__)
DB_PATH = Path(__file__).with_name("lifebalance.db")

def db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with db() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kind TEXT NOT NULL CHECK(kind IN ('income','expense')),
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL CHECK(amount > 0),
            tx_date TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS goals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            target REAL NOT NULL CHECK(target > 0),
            saved REAL NOT NULL DEFAULT 0 CHECK(saved >= 0),
            deadline TEXT
        );
        """)
        count = conn.execute("SELECT COUNT(*) FROM transactions").fetchone()[0]
        if count == 0:
            today = date.today().isoformat()
            samples = [
                ("income","Paga mujore","Paga",850,today),
                ("expense","Qiraja / banesa","Banesa",250,today),
                ("expense","Market","Ushqim",75,today),
                ("expense","Kafe dhe dalje","Lifestyle",28,today),
                ("expense","Transport","Transport",20,today),
            ]
            conn.executemany("INSERT INTO transactions(kind,title,category,amount,tx_date) VALUES(?,?,?,?,?)", samples)
        if conn.execute("SELECT COUNT(*) FROM goals").fetchone()[0] == 0:
            conn.execute("INSERT INTO goals(title,target,saved,deadline) VALUES(?,?,?,?)",
                         ("Fondi për udhëtim",1200,350,"2027-06-01"))
            conn.execute("INSERT INTO goals(title,target,saved,deadline) VALUES(?,?,?,?)",
                         ("Laptop i ri",1500,500,"2027-09-01"))

@app.route("/")
def index():
    with db() as conn:
        transactions = conn.execute("SELECT * FROM transactions ORDER BY tx_date DESC, id DESC LIMIT 8").fetchall()
        totals = conn.execute("""
            SELECT
              COALESCE(SUM(CASE WHEN kind='income' THEN amount END),0) income,
              COALESCE(SUM(CASE WHEN kind='expense' THEN amount END),0) expenses
            FROM transactions
        """).fetchone()
        goals = conn.execute("SELECT * FROM goals ORDER BY id DESC").fetchall()
        categories = conn.execute("""
            SELECT category, SUM(amount) amount FROM transactions
            WHERE kind='expense' GROUP BY category ORDER BY amount DESC
        """).fetchall()
    return render_template("index.html", transactions=transactions, totals=totals,
                           goals=goals, categories=categories)

@app.post("/transactions")
def add_transaction():
    kind = request.form.get("kind", "expense")
    title = request.form.get("title", "").strip()
    category = request.form.get("category", "").strip()
    try:
        amount = float(request.form.get("amount", "0"))
    except ValueError:
        amount = 0
    tx_date = request.form.get("tx_date") or date.today().isoformat()
    if kind in ("income", "expense") and title and category and amount > 0:
        with db() as conn:
            conn.execute("INSERT INTO transactions(kind,title,category,amount,tx_date) VALUES(?,?,?,?,?)",
                         (kind,title,category,amount,tx_date))
    return redirect(url_for("index"))

@app.post("/transactions/<int:tx_id>/delete")
def delete_transaction(tx_id):
    with db() as conn:
        conn.execute("DELETE FROM transactions WHERE id=?", (tx_id,))
    return redirect(url_for("index"))

@app.post("/goals")
def add_goal():
    title = request.form.get("title", "").strip()
    try:
        target = float(request.form.get("target", "0"))
    except ValueError:
        target = 0
    deadline = request.form.get("deadline") or None
    if title and target > 0:
        with db() as conn:
            conn.execute("INSERT INTO goals(title,target,deadline) VALUES(?,?,?)", (title,target,deadline))
    return redirect(url_for("index"))

@app.post("/goals/<int:goal_id>/save")
def save_goal(goal_id):
    try:
        amount = float(request.form.get("amount", "0"))
    except ValueError:
        amount = 0
    if amount > 0:
        with db() as conn:
            conn.execute("UPDATE goals SET saved = saved + ? WHERE id=?", (amount,goal_id))
    return redirect(url_for("index"))

@app.post("/goals/<int:goal_id>/delete")
def delete_goal(goal_id):
    with db() as conn:
        conn.execute("DELETE FROM goals WHERE id=?", (goal_id,))
    return redirect(url_for("index"))

@app.get("/api/summary")
def api_summary():
    with db() as conn:
        row = conn.execute("""
        SELECT COALESCE(SUM(CASE WHEN kind='income' THEN amount END),0) income,
               COALESCE(SUM(CASE WHEN kind='expense' THEN amount END),0) expenses
        FROM transactions""").fetchone()
    return jsonify(income=row["income"], expenses=row["expenses"], balance=row["income"]-row["expenses"])

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
