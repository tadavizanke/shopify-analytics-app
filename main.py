from flask import Flask, request, jsonify
from agent import process_question  # your existing logic in agent.py

app = Flask(__name__)

# ------------------ Flask API Route ------------------
@app.route('/ask', methods=['GET'])
def ask():
    question = request.args.get('question', '').strip()
    if not question:
        return jsonify({
            "question": "",
            "answer": "Please provide a question parameter.",
            "confidence": "low"
        })

    result = process_question(question)
    return jsonify(result)

# ------------------ Main Execution ------------------
if __name__ == "__main__":
    # Run Flask app instead of CLI loop
    app.run(debug=True)
