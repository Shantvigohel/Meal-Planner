from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
import sys

# === Load environment variables ===
load_dotenv()

# === Setup path for script import ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPTS_DIR = os.path.join(BASE_DIR, "scripts")
sys.path.append(SCRIPTS_DIR)

from predict_dish import get_top_recipes

# === Create Flask app ===
app = Flask(__name__)

# === Read allowed origins from .env ===
raw_origins = os.getenv("ALLOWED_ORIGINS", "")
allowed_origins = [origin.strip() for origin in raw_origins.split(",") if origin.strip()]

# === Configure CORS ===
CORS(app, resources={r"/*": {"origins": allowed_origins}}, supports_credentials=True)

# === Routes ===
@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No JSON received"}), 400

    feature = data.get("feature")
    value = data.get("value")

    if feature not in ["protein", "calories"] or value is None:
        return jsonify({"error": "Missing or invalid feature/value"}), 400

    try:
        top_recipes = get_top_recipes(feature, value)
        if not top_recipes:
            return jsonify({"message": "No matching recipes found."})
        return jsonify(top_recipes)
    except Exception as e:
        print("Prediction error:", e)
        return jsonify({"error": str(e)}), 500

# === Run the app ===
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)

