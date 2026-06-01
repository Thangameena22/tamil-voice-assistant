from flask import Flask, render_template, request, jsonify
import pandas as pd

app = Flask(__name__)

# Load CSV
df = pd.read_csv("qa.csv", encoding="utf-8")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():

    question = request.json["question"].strip().lower()

    # Remove unwanted symbols
    question = question.replace("?", "")
    question = question.replace(".", "")
    question = question.replace(",", "")
    question = question.replace("!", "")

    print("Received Question:", question)

    answer = "மன்னிக்கவும். இந்த கேள்விக்கான பதில் தரவுத்தளத்தில் இல்லை."

    for i in range(len(df)):

        db_question = str(df["question"][i]).strip().lower()

        db_question = db_question.replace("?", "")
        db_question = db_question.replace(".", "")
        db_question = db_question.replace(",", "")
        db_question = db_question.replace("!", "")

        # Flexible matching
        if question in db_question or db_question in question:
            answer = str(df["answer"][i])
            break

    return jsonify({"answer": answer})

if __name__ == "__main__":
    app.run(debug=True)