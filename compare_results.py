import pandas as pd
import os

# Base project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ✅ ORIGINAL dataset (ground truth)
original_csv = os.path.join(
    BASE_DIR,
    "upload_data_to_db",
    "phising_08012020_120000.csv"
)

# ✅ MODEL predictions
predicted_csv = os.path.join(
    BASE_DIR,
    "predictions",
    "predicted_file.csv"
)

# Load CSVs
phising_df = pd.read_csv(original_csv)
predicted_df = pd.read_csv(predicted_csv)

# Ensure Result column exists
if "Result" not in phising_df.columns or "Result" not in predicted_df.columns:
    raise ValueError("Both CSV files must contain a 'Result' column")

# Normalize labels (if needed)
# Normalize original labels
phising_df["Result"] = phising_df["Result"].map({
    -1: 0,
     1: 1,
    "phising": 0,
    "safe": 1
})

# Normalize predicted labels
predicted_df["Result"] = predicted_df["Result"].map({
    -1: 0,
     1: 1,
    "phising": 0,
    "safe": 1
})

# Compare
matching_values = (phising_df["Result"] == predicted_df["Result"]).sum()
total_rows = len(phising_df)
accuracy = matching_values / total_rows

print("Total Rows:", total_rows)
print("Matching values:", matching_values)
print(f"Accuracy score: {accuracy:.2f}")
