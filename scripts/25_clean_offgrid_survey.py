
import pandas as pd
from pathlib import Path

# 1. Load the original dataset
input_file = Path("data/raw/nea-offgrid-settlement-survey-rivers.csv")
output_file = Path("data/cleaned/offgrid_settlement_survey_cleaned.csv")
log_file = Path("data/cleaned/offgrid_quality_issues_log.csv")

df = pd.read_csv(input_file)

original_rows = len(df)
original_columns = list(df.columns)
original_duplicates = int(df.duplicated().sum())

# 2. Flag suspicious grid construction years
df["grid_year_review_flag"] = (
    df["grid_year_built"].notna()
    & ((df["grid_year_built"] < 1800) | (df["grid_year_built"] > 2022))
)

# 3. Flag crop descriptions with possible spelling variations
crop_columns = [
    column for column in df.columns
    if column.startswith("crop_cultivated_")
]

possible_crop_variants = {
    "plaintain",
    "palm karnel",
    "palm fruits"
}

def has_crop_variant(row):
    for value in row:
        if isinstance(value, str):
            text = value.strip().lower()
            if text in possible_crop_variants:
                return True
            if "plaintain" in text:
                return True
    return False

df["crop_spelling_review_flag"] = df[crop_columns].apply(
    has_crop_variant, axis=1
)

# 4. Export cleaned dataset
df.to_csv(output_file, index=False)

# 5. Create a quality issues log
empty_columns = [
    column for column in original_columns
    if pd.read_csv(input_file, usecols=[column])[column].isna().all()
]

issues = [
    {
        "issue": "Completely empty columns",
        "affected_records": len(empty_columns),
        "details": ", ".join(empty_columns),
        "decision": "Retained columns; no values available."
    },
    {
        "issue": "Suspicious grid construction year",
        "affected_records": int(df["grid_year_review_flag"].sum()),
        "details": "Grid year outside the expected survey-era range.",
        "decision": "Flagged for review; original values retained."
    },
    {
        "issue": "Possible crop spelling variations",
        "affected_records": int(df["crop_spelling_review_flag"].sum()),
        "details": "Examples include plaintain and palm karnel.",
        "decision": "Flagged for review; original descriptions retained."
    },
    {
        "issue": "Exact duplicate rows",
        "affected_records": original_duplicates,
        "details": "Exact duplicate records in the original dataset.",
        "decision": "No records removed."
    }
]

pd.DataFrame(issues).to_csv(log_file, index=False)

# 6. Verify exported dataset
cleaned = pd.read_csv(output_file)

print("\nOFF-GRID CLEANING VALIDATION")
print("=" * 55)
print("Original rows:", original_rows)
print("Cleaned rows:", len(cleaned))
print("Original columns:", len(original_columns))
print("Cleaned columns:", len(cleaned.columns))
print("Exact duplicates in original:", original_duplicates)
print("Suspicious grid years flagged:", int(cleaned["grid_year_review_flag"].sum()))
print("Crop spelling review flags:", int(cleaned["crop_spelling_review_flag"].sum()))
print("Completely empty columns:", len(empty_columns))
print("Missing values preserved:", 
      int(df[original_columns].isna().sum().sum()) ==
      int(cleaned[original_columns].isna().sum().sum()))
print("Original columns preserved:",
      all(column in cleaned.columns for column in original_columns))

print("\nFiles created:")
print(output_file)
print(log_file)
print("\nOFF-GRID CLEANING COMPLETED")

