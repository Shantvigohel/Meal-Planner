import csv
import os

# Define paths
input_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "processed", "cleaned_veg_recipes.csv"))
output_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "processed", "cleaned_veg_recipes_fixed.csv"))

expected_columns = 5
fixed_rows = []

with open(input_path, 'r', encoding='utf-8') as file:
    reader = csv.reader(file)
    for idx, row in enumerate(reader, start=1):
        if len(row) == expected_columns:
            fixed_rows.append(row)
        else:
            print(f"❌ Skipped Line {idx} (has {len(row)} columns): {row}")

# Write fixed data to new CSV
with open(output_path, 'w', encoding='utf-8', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(fixed_rows)

print(f"✅ Fixed CSV written to: {output_path}")
print(f"✅ Total clean rows: {len(fixed_rows)}")
