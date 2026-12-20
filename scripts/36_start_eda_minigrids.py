# ============================================================
# NIGERIA ELECTRIFICATION ATLAS
# MINI-GRID DATASET: EXPLORATORY DATA ANALYSIS
# ============================================================

import pandas as pd
from pathlib import Path

# ------------------------------------------------------------
# 1. SET PROJECT PATHS
# ------------------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_DIR / "data" / "cleaned" / "minigrids_cleaned.csv"

# ------------------------------------------------------------
# 2. LOAD DATASET
# ------------------------------------------------------------

df = pd.read_csv(DATA_FILE)

print("\n" + "=" * 60)
print("MINI-GRID DATASET: EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# ------------------------------------------------------------
# 3. GENERAL DATASET INFORMATION
# ------------------------------------------------------------

print("\n1. DATASET OVERVIEW")
print("-" * 40)

print(f"Number of records: {df.shape[0]}")
print(f"Number of columns: {df.shape[1]}")
print(f"Total cells: {df.size}")

print("\nColumn names:")
print(df.columns.tolist())

print("\nDataset information:")
df.info()

# ------------------------------------------------------------
# 4. MISSING VALUES
# ------------------------------------------------------------

print("\n2. MISSING VALUE ANALYSIS")
print("-" * 40)

missing = df.isnull().sum()

missing_summary = pd.DataFrame({
    "Missing Count": missing,
    "Missing Percentage": (missing / len(df) * 100).round(2)
})

missing_summary = missing_summary[
    missing_summary["Missing Count"] > 0
].sort_values(by="Missing Count", ascending=False)

if missing_summary.empty:
    print("No missing values found.")
else:
    print(missing_summary)

# ------------------------------------------------------------
# 5. DUPLICATE CHECKS
# ------------------------------------------------------------

print("\n3. DUPLICATE CHECKS")
print("-" * 40)

print(f"Exact duplicate rows: {df.duplicated().sum()}")

if "FID" in df.columns:
    print(f"Duplicate FIDs: {df['FID'].duplicated().sum()}")

if "community" in df.columns:
    print(
        "Duplicate community names:",
        df["community"].duplicated().sum()
    )

# ------------------------------------------------------------
# 6. COMMUNITY AND LOCATION ANALYSIS
# ------------------------------------------------------------

print("\n4. COMMUNITY AND LOCATION")
print("-" * 40)

for column in ["lga_name", "community"]:
    if column in df.columns:
        print(f"\n{column} distribution:")
        print(df[column].value_counts(dropna=False))

# ------------------------------------------------------------
# 7. POWER CAPACITY ANALYSIS
# ------------------------------------------------------------

print("\n5. INSTALLED POWER CAPACITY")
print("-" * 40)

if "power_kw" in df.columns:

    print(df["power_kw"].describe())

    print("\nPower capacity by community:")

    capacity = df[
        ["community", "power_kw"]
    ].sort_values(by="power_kw", ascending=False)

    print(capacity.to_string(index=False))

    print(
        f"\nTotal installed capacity: "
        f"{df['power_kw'].sum():,.2f} kW"
    )

# ------------------------------------------------------------
# 8. CATEGORICAL DATA ANALYSIS
# ------------------------------------------------------------

print("\n6. MINI-GRID CHARACTERISTICS")
print("-" * 40)

categorical_columns = [
    "power_system",
    "status",
    "fund_type",
    "project",
    "owner",
    "condition",
    "located"
]

for column in categorical_columns:

    if column in df.columns:

        print(f"\n{column} distribution:")
        print(df[column].value_counts(dropna=False))

# ------------------------------------------------------------
# 9. CONNECTIONS ANALYSIS
# ------------------------------------------------------------

print("\n7. NUMBER OF CONNECTIONS")
print("-" * 40)

if "number_of_connections" in df.columns:

    print(df["number_of_connections"].describe())

    print(
        "\nMissing connection records:",
        df["number_of_connections"].isna().sum()
    )

    print("\nRecorded connection values:")
    print(df["number_of_connections"].dropna().tolist())

# ------------------------------------------------------------
# 10. COORDINATE CHECK
# ------------------------------------------------------------

print("\n8. GEOGRAPHICAL COORDINATES")
print("-" * 40)

coordinate_columns = ["lat", "lon"]

if all(column in df.columns for column in coordinate_columns):

    print(df[["community", "lat", "lon"]].to_string(index=False))

    print("\nMissing latitude values:", df["lat"].isna().sum())
    print("Missing longitude values:", df["lon"].isna().sum())

# ------------------------------------------------------------
# 11. EXISTING DATA QUALITY FLAGS
# ------------------------------------------------------------

print("\n9. DATA QUALITY FLAGS")
print("-" * 40)

flag_columns = [
    column for column in df.columns
    if column.endswith("_flag")
]

if flag_columns:

    for column in flag_columns:

        print(f"\n{column}:")
        print(df[column].value_counts(dropna=False))

else:
    print("No data quality flag columns found.")

# ------------------------------------------------------------
# 12. FINAL SUMMARY
# ------------------------------------------------------------

print("\n10. EDA SUMMARY")
print("-" * 40)

print(f"Total mini-grid records: {len(df)}")

if "community" in df.columns:
    print(f"Unique communities: {df['community'].nunique()}")

if "lga_name" in df.columns:
    print(f"LGAs represented: {df['lga_name'].nunique()}")

if "power_kw" in df.columns:
    print(f"Total recorded capacity: {df['power_kw'].sum():,.2f} kW")

print("\nMini-grid exploratory data analysis completed.")
print("=" * 60)