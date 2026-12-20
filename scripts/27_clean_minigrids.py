
import pandas as pd
from pathlib import Path

# 1. Load original data
input_file = Path("data/raw/nea-minigrids-rivers.csv")
output_file = Path("data/cleaned/minigrids_cleaned.csv")
log_file = Path("data/cleaned/minigrids_quality_issues_log.csv")

df = pd.read_csv(input_file)

original_rows = len(df)
original_columns = list(df.columns)

# 2. Add quality review flags
df["connections_missing_flag"] = df["number_of_connections"].isna()

df["fund_type_missing_flag"] = df["fund_type"].isna()

df["location_confirmation_flag"] = (
    df["located"].astype("string").str.strip().str.lower() == "maybe"
)

# 3. Check latitude and longitude against geometry
import re

def coordinates_match(row):
    match = re.search(
        r"POINT\s*\(\s*([-+]?\d*\.?\d+)\s+([-+]?\d*\.?\d+)\s*\)",
        str(row["geom"])
    )

    if not match:
        return False

    geometry_lon = float(match.group(1))
    geometry_lat = float(match.group(2))

    return (
        abs(geometry_lat - row["lat"]) <= 0.00001
        and abs(geometry_lon - row["lon"]) <= 0.00001
    )

df["coordinate_review_flag"] = ~df.apply(
    coordinates_match, axis=1
)

# 4. Export cleaned data
df.to_csv(output_file, index=False)

# 5. Create quality issues log
issues = [
    {
        "issue": "Missing connection counts",
        "affected_records": int(df["connections_missing_flag"].sum()),
        "decision": "Flagged; original missing values retained."
    },
    {
        "issue": "Missing funding type",
        "affected_records": int(df["fund_type_missing_flag"].sum()),
        "decision": "Column retained; missing values not invented."
    },
    {
        "issue": "Unconfirmed location",
        "affected_records": int(df["location_confirmation_flag"].sum()),
        "decision": "Flagged for verification; original values retained."
    },
    {
        "issue": "Coordinate and geometry mismatch",
        "affected_records": int(df["coordinate_review_flag"].sum()),
        "decision": "Flagged for review; original coordinates retained."
    }
]

pd.DataFrame(issues).to_csv(log_file, index=False)

# 6. Validate exported data
cleaned = pd.read_csv(output_file)

print("\nMINI-GRID CLEANING VALIDATION")
print("=" * 55)

print("Original rows:", original_rows)
print("Cleaned rows:", len(cleaned))
print("Original columns:", len(original_columns))
print("Cleaned columns:", len(cleaned.columns))
print("Exact duplicates:", df.duplicated(subset=original_columns).sum())

print("Missing connections flagged:",
      int(cleaned["connections_missing_flag"].sum()))

print("Missing funding types flagged:",
      int(cleaned["fund_type_missing_flag"].sum()))

print("Unconfirmed locations flagged:",
      int(cleaned["location_confirmation_flag"].sum()))

print("Coordinate mismatches flagged:",
      int(cleaned["coordinate_review_flag"].sum()))

print("Original columns preserved:",
      all(column in cleaned.columns for column in original_columns))

print("Original missing values preserved:",
      df[original_columns].isna().sum().equals(
          cleaned[original_columns].isna().sum()
      ))

print("\nFiles created:")
print(output_file)
print(log_file)

print("\nMINI-GRID CLEANING COMPLETED")

