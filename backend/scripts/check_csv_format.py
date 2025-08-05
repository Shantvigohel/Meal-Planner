import csv
import os

# Dynamically get absolute path
csv_path = os.path.join(os.path.dirname(__file__), "..", "data", "processed", "cleaned_veg_recipes.csv")
csv_path = os.path.abspath(csv_path)
expected_columns = 5

print(f"🔍 Checking file at: {csv_path}")

with open(csv_path, 'r', encoding='utf-8') as file:
    reader = csv.reader(file)
    for idx, row in enumerate(reader, start=1):
        if len(row) != expected_columns:
            print(f"⚠️ Line {idx} has {len(row)} columns: {row}")
