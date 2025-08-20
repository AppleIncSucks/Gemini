from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
import os
from dotenv import load_dotenv
import logging

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Load environment variables
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Configure Gemini API
genai.configure(api_key=GEMINI_API_KEY)

# Choose a model (gemini-1.5-flash for free tier compatibility)
MODEL_NAME = "gemini-1.5-flash"

def query_gemini(prompt):
    """Send a request to Gemini API for text generation."""
    try:
        model = genai.GenerativeModel(MODEL_NAME)
        response = model.generate_content(prompt)
        return {"generated_text": response.text}
    except Exception as e:
        logger.error("Gemini API Error: %s", str(e))
        return {"error": f"API error: {str(e)}"}

@app.route("/generate", methods=["POST"])
def generate_text():
    """API endpoint to generate text from a prompt."""
    data = request.get_json()
    prompt = data.get("prompt")
    
    if not prompt:
        return jsonify({"error": "No prompt provided"}), 400
    
    result = query_gemini(prompt)
    return jsonify(result)

@app.route("/", methods=["GET"])
def health_check():
    """Health check endpoint."""
    return jsonify({"status": "Backend is running"}), 200

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))  # Use Render's PORT or default to 5000 locally
    app.run(debug=True, host="0.0.0.0", port=port)