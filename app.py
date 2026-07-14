from flask import Flask, render_template, request
import pandas as pd
import sqlite3
import os
from summarizer import generate_summary

app = Flask(__name__)

# -------------------------------
# Paths
# -------------------------------
DATABASE = "database/reviewdigest.db"
DATASET = "dataset/Womens Clothing E-Commerce Reviews.csv"

os.makedirs("database", exist_ok=True)

# -------------------------------
# Initialize Database
# -------------------------------
def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS summaries(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        review TEXT,
        summary TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

# -------------------------------
# Home Page
# -------------------------------
@app.route("/")
def index():
    return render_template("index.html")

# -------------------------------
# Generate Summary
# -------------------------------
@app.route("/summarize", methods=["POST"])
def summarize():

    review = request.form["review"]

    summary = generate_summary(review)

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO summaries(review, summary) VALUES (?, ?)",
        (review, summary)
    )

    conn.commit()
    conn.close()

    return render_template(
        "summary.html",
        review=review,
        summary=summary
    )

# -------------------------------
# Dashboard
# -------------------------------
@app.route("/dashboard")
def dashboard():

    df = pd.read_csv(DATASET)

    # Detect rating column automatically
    rating_column = None

    for col in df.columns:
        if col.lower() == "rating":
            rating_column = col
            break

    if rating_column is None:
        return "Rating column not found in dataset."

    total = len(df)
    positive = len(df[df[rating_column] >= 4])
    neutral = len(df[df[rating_column] == 3])
    negative = len(df[df[rating_column] <= 2])

    return render_template(
        "dashboard.html",
        total=total,
        positive=positive,
        neutral=neutral,
        negative=negative
    )

# -------------------------------
# Run App
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)