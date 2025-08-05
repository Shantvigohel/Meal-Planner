import os
import pandas as pd
import joblib

# === Paths ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))        # backend/scripts/
BACKEND_DIR = os.path.dirname(BASE_DIR)                      # backend/
DATA_PATH = os.path.join(BACKEND_DIR, "data", "processed", "cleaned_veg_recipes_fixed.csv")
MODEL_DIR = os.path.join(BACKEND_DIR, "model")

ALLOWED_FEATURES = ['calories', 'protein']

# === Load dataset ===
if not os.path.exists(DATA_PATH):
    raise FileNotFoundError(f"❌ Dataset not found at: {DATA_PATH}")
df_full = pd.read_csv(DATA_PATH)

# === Load models once ===
MODELS = {}
SCALERS = {}

for feat in ALLOWED_FEATURES:
    model_path = os.path.join(MODEL_DIR, f"{feat}_recommender.pkl")
    scaler_path = os.path.join(MODEL_DIR, f"{feat}_scaler.pkl")
    if not os.path.exists(model_path) or not os.path.exists(scaler_path):
        raise FileNotFoundError(f"❌ Model or scaler for {feat} not found. Please train first.")
    MODELS[feat] = joblib.load(model_path)
    SCALERS[feat] = joblib.load(scaler_path)

# === Main function to call ===
def get_top_recipes(feature: str, value: float):
    feature = feature.strip().lower()
    if feature not in ALLOWED_FEATURES:
        return {"error": "Invalid feature. Choose 'calories' or 'protein'."}
    try:
        value = float(value)
    except ValueError:
        return {"error": "Value must be a number."}
    if value <= 0:
        return {"error": "Value must be a positive number."}

    df = df_full[['name', 'ingredients', 'calories', 'protein', 'steps']].copy()
    df = df.dropna()
    df = df[df[feature].apply(lambda x: str(x).replace('.', '', 1).isdigit())]
    df[feature] = df[feature].astype(float)
    df = df[df[feature] > 0].reset_index(drop=True)

    model = MODELS[feature]
    scaler = SCALERS[feature]

    X_all = df[[feature]].values
    X_scaled = scaler.transform(X_all)
    value_scaled = scaler.transform([[value]])

    distances, indices = model.kneighbors(value_scaled, n_neighbors=min(100, len(df)))

    recommended = []
    range_limit = 10
    max_range_limit = 50

    while len(recommended) < 10 and range_limit <= max_range_limit:
        recommended.clear()
        for idx in indices[0]:
            row = df.iloc[idx]
            actual_value = float(row[feature])
            if value - range_limit <= actual_value <= value + range_limit:
                if row["name"] not in [r["name"] for r in recommended]:
                    recommended.append({
                        "name": str(row["name"]),
                        "ingredients": str(row["ingredients"]),
                        "calories": float(row["calories"]),
                        "protein": float(row["protein"]),
                        "steps": str(row["steps"])
                    })
                    if len(recommended) == 10:
                        break
        if len(recommended) < 10:
            range_limit += 5

    return recommended if recommended else {"message": "No matching recipes found."}
