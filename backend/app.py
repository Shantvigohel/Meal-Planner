from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
import os

# === Path config ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPTS_DIR = os.path.join(BASE_DIR, "scripts")
sys.path.append(SCRIPTS_DIR)

from predict_dish import get_top_recipes

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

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

if __name__ == "__main__":
    app.run(debug=True)
