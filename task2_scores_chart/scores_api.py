# Task 2 needs data "fetched from an API" about student test scores. There's
# no real public API for that (it'd be private school data), so I spun up
# a tiny Flask API of my own serving a sample dataset. fetch_scores_chart.py
# talks to this over actual HTTP, same as it would talk to any real API -
# run this file first and leave it running.

from flask import Flask, jsonify

app = Flask(__name__)

STUDENT_SCORES = [
    {"student": "Aarav", "score": 78},
    {"student": "Bhavya", "score": 92},
    {"student": "Chirag", "score": 65},
    {"student": "Divya", "score": 88},
    {"student": "Esha", "score": 54},
    {"student": "Farhan", "score": 73},
    {"student": "Gayatri", "score": 95},
    {"student": "Harsha", "score": 60},
    {"student": "Isha", "score": 82},
    {"student": "Jatin", "score": 70},
]


@app.route("/api/scores", methods=["GET"])
def get_scores():
    return jsonify(STUDENT_SCORES)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5050, debug=False)
