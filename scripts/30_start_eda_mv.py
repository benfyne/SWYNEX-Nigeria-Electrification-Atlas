
import pandas as pd

# ==========================================================
# NIGERIA ELECTRIFICATION ATLAS
# DATASET: MV DISTRIBUTION LINES
# STAGE: EXPLORATORY DATA ANALYSIS
# ==========================================================

# 1. LOAD DATASET
df = pd.read_csv(
    "data/cleaned/mv_distribution_lines_cleaned.csv"
)

print("=" * 65)
print("MV DISTRIBUTION LINES: EXPLORATORY DATA ANALYSIS")
print("=" * 65)


# 2. DATASET OVERVIEW
print("\n1. DATASET OVERVIEW")
print(f"Total records: {df.shape[0]}")
print(f"Total columns: {df.shape[1]}")

print("\nFIRST FIVE RECORDS")

# Exclude geometry from the preview because it contains
# very long coordinate strings. The data itself is unchanged.
preview_columns = [
    column for column in df.columns
    if column != "geom"
]

print(df[preview_columns].head().to_string(index=False))


# 3. DATASET STRUCTURE
print("\n2. DATASET STRUCTURE")
df.info()


# 4. COLUMN DATA TYPES
print("\n3. COLUMN DATA TYPES")
print(df.dtypes.to_string())


# 5. MISSING VALUE ANALYSIS
print("\n4. MISSING VALUE ANALYSIS")

missing_summary = pd.DataFrame({
    "Missing_Count": df.isnull().sum(),
    "Missing_Percentage": (
        df.isnull().mean() * 100
    ).round(2)
})

print(missing_summary.to_string())


# 6. DUPLICATE ANALYSIS
print("\n5. DUPLICATE ANALYSIS")
print(f"Exact duplicate rows: {df.duplicated().sum()}")


# 7. STATISTICAL SUMMARY
print("\n6. STATISTICAL SUMMARY")
print(df.describe(include="all").T.to_string())


# 8. COLUMN CLASSIFICATION
print("\n7. COLUMN CLASSIFICATION")

numerical_columns = df.select_dtypes(
    include="number"
).columns.tolist()

categorical_columns = df.select_dtypes(
    include="str"
).columns.tolist()

boolean_columns = df.select_dtypes(
    include="bool"
).columns.tolist()

print("\nNumerical columns:")
print(numerical_columns)

print("\nCategorical columns:")
print(categorical_columns)

print("\nBoolean columns:")
print(boolean_columns)


# 9. CATEGORICAL DISTRIBUTION ANALYSIS
print("\n" + "=" * 65)
print("8. CATEGORICAL DISTRIBUTION ANALYSIS")
print("=" * 65)

analysis_columns = [
    "pline_name",
    "pline_type",
    "pline_cond",
    "pole_type",
    "pole_condi",
    "substation"
]

for column in analysis_columns:

    print("\n" + "-" * 55)
    print(column.upper())
    print("-" * 55)

    counts = df[column].value_counts(dropna=False)

    percentages = (
        df[column]
        .value_counts(dropna=False, normalize=True)
        * 100
    ).round(2)

    summary = pd.DataFrame({
        "Count": counts,
        "Percentage": percentages
    })

    print(summary.to_string())


# 10. DATA QUALITY FLAG ANALYSIS
print("\n" + "=" * 65)
print("9. DATA QUALITY FLAG ANALYSIS")
print("=" * 65)

quality_flags = [
    "geometry_repeat_flag",
    "classification_review_flag",
    "missing_classification_flag",
    "missing_condition_flag",
    "substation_review_flag"
]

for column in quality_flags:

    print(f"\n{column.upper()}")

    print(df[column].value_counts().to_string())


# 11. UNIQUE VALUE ANALYSIS
print("\n" + "=" * 65)
print("10. UNIQUE VALUE ANALYSIS")
print("=" * 65)

for column in analysis_columns:

    print(
        f"{column}: "
        f"{df[column].nunique(dropna=True)} unique values"
    )


# 12. FINAL SUMMARY
print("\n" + "=" * 65)
print("11. FINAL EDA SUMMARY")
print("=" * 65)

print(f"Total records: {len(df)}")
print(f"Total columns: {len(df.columns)}")

print(
    "Columns containing missing values: "
    f"{(df.isnull().sum() > 0).sum()}"
)

print(f"Exact duplicate rows: {df.duplicated().sum()}")

print("\nINITIAL EDA COMPLETED SUCCESSFULLY")
print("=" * 65)
