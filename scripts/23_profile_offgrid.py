
import pandas as pd

# ==========================================
# 1. LOAD THE OFF-GRID SETTLEMENT DATASET
# ==========================================

input_file = (
    "data/raw/"
    "nea-offgrid-settlement-survey-rivers.csv"
)

df = pd.read_csv(input_file)


# ==========================================
# 2. BASIC DATASET INFORMATION
# ==========================================

print("\nOFF-GRID SETTLEMENT SURVEY")
print("=" * 70)

print("\nDATASET DIMENSIONS")

print("Number of records:", df.shape[0])
print("Number of columns:", df.shape[1])


# ==========================================
# 3. COLUMN NAMES
# ==========================================

print("\nCOLUMN NAMES")
print("=" * 70)

for number, column in enumerate(df.columns, start=1):
    print(f"{number}. {column}")


# ==========================================
# 4. FIRST FIVE RECORDS
# ==========================================

print("\nFIRST FIVE RECORDS")
print("=" * 70)

print(df.head().to_string())


# ==========================================
# 5. DATA TYPES
# ==========================================

print("\nDATA TYPES")
print("=" * 70)

print(df.dtypes.to_string())


# ==========================================
# 6. DATASET INFORMATION
# ==========================================

print("\nDATASET INFORMATION")
print("=" * 70)

df.info()


# ==========================================
# 7. MISSING VALUE ANALYSIS
# ==========================================

print("\nMISSING VALUE ANALYSIS")
print("=" * 70)

missing_counts = df.isna().sum()

missing_percentages = (
    df.isna().mean() * 100
).round(2)

missing_summary = pd.DataFrame({
    "missing_count": missing_counts,
    "missing_percentage": missing_percentages
})

missing_summary = missing_summary.sort_values(
    by="missing_count",
    ascending=False
)

print(missing_summary.to_string())


# ==========================================
# 8. DUPLICATE ANALYSIS
# ==========================================

print("\nDUPLICATE ANALYSIS")
print("=" * 70)

print(
    "Exact duplicate rows:",
    df.duplicated().sum()
)

if "FID" in df.columns:
    print(
        "Repeated FID values:",
        df["FID"].duplicated().sum()
    )


# ==========================================
# 9. UNIQUE VALUE COUNTS
# ==========================================

print("\nUNIQUE VALUE COUNTS")
print("=" * 70)

for column in df.columns:

    unique_count = df[column].nunique(dropna=True)

    print(f"{column}: {unique_count} unique values")


# ==========================================
# 10. NUMERIC COLUMN SUMMARY
# ==========================================

print("\nNUMERIC COLUMN SUMMARY")
print("=" * 70)

numeric_columns = df.select_dtypes(
    include="number"
).columns

if len(numeric_columns) > 0:

    print(
        df[numeric_columns]
        .describe()
        .to_string()
    )

else:

    print("No numeric columns detected.")


# ==========================================
# 11. CATEGORICAL COLUMN SUMMARY
# ==========================================

print("\nCATEGORICAL COLUMN SUMMARY")
print("=" * 70)

categorical_columns = df.select_dtypes(
    include=["object", "str"]
).columns

for column in categorical_columns:

    print(f"\nCOLUMN: {column}")

    print(
        df[column]
        .value_counts(dropna=False)
        .head(10)
        .to_string()
    )


# ==========================================
# 12. COMPLETION MESSAGE
# ==========================================

print("\n" + "=" * 70)

print("OFF-GRID DATASET PROFILING COMPLETED")

print("=" * 70)
