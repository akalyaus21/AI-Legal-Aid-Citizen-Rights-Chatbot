from flask import Flask, request, jsonify, send_from_directory
from backend.logic import get_answer

app = Flask(__name__, static_folder="frontend", static_url_path="")

@app.route("/")
def home():
    return send_from_directory("frontend", "index.html")

@app.route("/chat")
def chat():
    return send_from_directory("frontend", "chat.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data["question"]

    answer = get_answer(question)

    return jsonify({
        "answer": answer
    })

if __name__ == "__main__":
    app.run(debug=True)