import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from google import genai

# Load environment variables securely
load_dotenv()

app = Flask(__name__)

# Initialize the new Google GenAI client
# It automatically detects the GEMINI_API_KEY from your environment
client = genai.Client()

# Using the latest stable model
MODEL_ID = "gemini-2.5-flash"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    question = data.get("question")
    if not question:
        return jsonify({"error": "Question cannot be empty"}), 400

    prompt = f"You are EduGenie, a helpful learning assistant. Answer the following student question clearly, encouragingly, and concisely: {question}"
    
    try:
        response = client.models.generate_content(
            model=MODEL_ID,
            contents=prompt,
        )
        return jsonify({"result": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/quiz", methods=["POST"])
def quiz():
    data = request.get_json()
    topic = data.get("topic")
    if not topic:
        return jsonify({"error": "Topic cannot be empty"}), 400

    prompt = f"Generate a short multiple-choice quiz (3 questions) for a student on the topic: {topic}. Include the correct answers clearly at the bottom."
    
    try:
        response = client.models.generate_content(
            model=MODEL_ID,
            contents=prompt,
        )
        return jsonify({"result": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/summary", methods=["POST"])
def summary():
    data = request.get_json()
    material = data.get("material")
    if not material:
        return jsonify({"error": "Study material cannot be empty"}), 400

    prompt = f"Please provide a clear, bulleted summary of the following study material. Highlight the key points to make it easy for a student to review:\n\n{material}"
    
    try:
        response = client.models.generate_content(
            model=MODEL_ID,
            contents=prompt,
        )
        return jsonify({"result": response.text})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True)