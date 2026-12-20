
import pandas as pd
from pathlib import Path

# ==========================================
# OFF-GRID SETTLEMENT SURVEY: INITIAL EDA
# ==========================================

print("\nOFF-GRID SETTLEMENT SURVEY: EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# 1. Define project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "cleaned" / "offgrid_settlement_survey_cleaned.csv"

# 2. Load cleaned dataset
df = pd.read_csv(DATA_PATH)

print("\n1. DATASET OVERVIEW")
print("-" * 40)

print(f"Total rows: {df.shape[0]}")
print(f"Total columns: {df.shape[1]}")
print(f"Total cells: {df.size}")

# 3. Inspect column names and data types
print("\n2. COLUMN NAMES AND DATA TYPES")
print("-" * 40)

print(df.dtypes.to_string())

# 4. Missing values
print("\n3. MISSING VALUE ANALYSIS")
print("-" * 40)

missing = pd.DataFrame({
    "Missing Count": df.isnull().sum(),
    "Missing Percentage": (df.isnull().mean() * 100).round(2)
})

missing = missing[missing["Missing Count"] > 0]
missing = missing.sort_values(
    by="Missing Percentage",
    ascending=False
)

print(missing.to_string())

print(f"\nColumns with missing values: {len(missing)}")
print(f"Completely empty columns: {(df.isnull().all()).sum()}")

# 5. Duplicate analysis
print("\n4. DUPLICATE ANALYSIS")
print("-" * 40)

print(f"Exact duplicate rows: {df.duplicated().sum()}")

if "FID" in df.columns:
    print(f"Repeated FID values: {df['FID'].duplicated().sum()}")

# 6. Categorical column summaries
print("\n5. CATEGORICAL DATA DISTRIBUTIONS")
print("-" * 40)

categorical_columns = [
    "lga_name",
    "community",
    "grid_presence",
    "grid_functionality",
    "crop_cultivated_primary",
    "income_source_primary"
]

for column in categorical_columns:
    if column in df.columns:
        print(f"\n{column}")
        print(df[column].value_counts(dropna=False).to_string())

# 7. Numerical column summaries
print("\n6. NUMERICAL DATA SUMMARY")
print("-" * 40)

numeric_columns = df.select_dtypes(include="number")

if not numeric_columns.empty:
    print(numeric_columns.describe().round(2).to_string())
else:
    print("No numerical columns found.")

# 8. Inspect survey date
print("\n7. SURVEY DATE INFORMATION")
print("-" * 40)

if "survey_date" in df.columns:
    print(df["survey_date"].value_counts(dropna=False).sort_index().to_string())

# 9. Check selected infrastructure columns
print("\n8. INFRASTRUCTURE COLUMN INSPECTION")
print("-" * 40)

infrastructure_columns = [
    column for column in df.columns
    if column.startswith(("count_", "building_count"))
]

print(f"Infrastructure-related columns found: {len(infrastructure_columns)}")

for column in infrastructure_columns:
    print(f"\n{column}")
    print(df[column].value_counts(dropna=False).head(10).to_string())

print("\n" + "=" * 60)
print("OFF-GRID SETTLEMENT SURVEY INITIAL EDA COMPLETED")
print("=" * 60)
