import os
import pandas as pd
import joblib
from sklearn.neighbors import NearestNeighbors
from sklearn.preprocessing import StandardScaler

# === Paths relative to backend folder ===
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # backend/scripts/
BACKEND_DIR = os.path.dirname(BASE_DIR)  # backend/

DATA_DIR = os.path.join(BACKEND_DIR, "data", "processed")
MODEL_DIR = os.path.join(BACKEND_DIR, "model")
DATA_FILE = "cleaned_veg_recipes_fixed.csv"  # 👈 Use fixed CSV

REQUIRED_COLUMNS = ['name', 'calories', 'protein']
FEATURES = ['calories', 'protein']
N_NEIGHBORS = 10

# === Load dataset ===
data_path = os.path.join(DATA_DIR, DATA_FILE)
if not os.path.exists(data_path):
    raise FileNotFoundError(f"❌ Dataset not found at {data_path}")

df = pd.read_csv(data_path)
print(f"✅ Loaded data from: {data_path}")
print(f"📊 Initial rows: {len(df)}")

# === Validate required columns ===
missing_cols = [col for col in REQUIRED_COLUMNS if col not in df.columns]
if missing_cols:
    raise ValueError(f"❌ Missing required columns: {missing_cols}")

# === Filter and clean data ===
df = df[REQUIRED_COLUMNS].dropna()
df = df[df['calories'].apply(lambda x: str(x).replace('.', '', 1).isdigit())]
df = df[df['protein'].apply(lambda x: str(x).replace('.', '', 1).isdigit())]
df = df.astype({'calories': float, 'protein': float})
df = df[(df['calories'] > 0) & (df['protein'] > 0)]

print(f"✅ Cleaned valid rows: {len(df)}")

if df.empty:
    raise ValueError("❌ No valid data after cleaning. Check the dataset.")

# === Create model output directory ===
os.makedirs(MODEL_DIR, exist_ok=True)

# === Save recipe names for indexing ===
recipe_names = df['name'].tolist()
metadata_path = os.path.join(MODEL_DIR, "recipe_names.pkl")
joblib.dump(recipe_names, metadata_path)
print(f"📁 Saved recipe names to: {metadata_path}")

# === Train and save models ===
for feature in FEATURES:
    print(f"\n🔧 Training model for: {feature}")

    X = df[[feature]].values
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = NearestNeighbors(n_neighbors=N_NEIGHBORS)
    model.fit(X_scaled)

    model_path = os.path.join(MODEL_DIR, f"{feature}_recommender.pkl")
    scaler_path = os.path.join(MODEL_DIR, f"{feature}_scaler.pkl")
    joblib.dump(model, model_path)
    joblib.dump(scaler, scaler_path)

    print(f"✅ Model saved: {model_path}")
    print(f"✅ Scaler saved: {scaler_path}")

print("\n🏁 All models trained and saved successfully.")
