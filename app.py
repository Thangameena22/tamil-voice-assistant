from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

DB_FILE = "knowledge.json"


def load_data():
    if not os.path.exists(DB_FILE):
        with open(DB_FILE, "w", encoding="utf-8") as f:
            json.dump([], f, ensure_ascii=False)

    with open(DB_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def save_data(data):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/admin")
def admin():
    return render_template("admin.html")


@app.route("/add", methods=["POST"])
def add():

    data = load_data()

    question = request.json["question"].strip()
    answer = request.json["answer"].strip()

    data.append({
        "question": question,
        "answer": answer
    })

    save_data(data)

    return jsonify({"status": "success"})


@app.route("/questions")
def questions():
    return jsonify(load_data())


@app.route("/ask", methods=["POST"])
def ask():

    user_question = request.json["question"].strip().lower()

    answer = "மன்னிக்கவும். இந்த கேள்விக்கான பதில் இல்லை."

    data = load_data()

    for item in data:

        q = item["question"].strip().lower()

        if user_question in q or q in user_question:
            answer = item["answer"]
            break

    return jsonify({"answer": answer})


if __name__ == "__main__":
    app.run(debug=True)