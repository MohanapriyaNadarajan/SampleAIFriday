from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai

app = Flask(__name__)
CORS(app)

genai.configure(api_key="YOUR_API_KEY")

model = genai.GenerativeModel("gemini-1.5-flash")

@app.route("/generate", methods=["POST"])
def generate():

    data = request.json
    user_input = data["input"]

    prompt = f"""
    Analyze this request:
    {user_input}

    Provide business justification,
    risk analysis,
    approval recommendation.
    """

    response = model.generate_content(prompt)

    return jsonify({
        "response": response.text
    })

if __name__ == "__main__":
    app.run(debug=True)