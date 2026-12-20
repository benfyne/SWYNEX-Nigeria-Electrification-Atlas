
import pandas as pd

# ==========================================
# 1. LOAD THE ORIGINAL DATASET
# ==========================================

df = pd.read_csv(
    "data/raw/nea-mv-distribution-lines-rivers.csv"
)

# Create a separate working copy
cleaned_df = df.copy()


# ==========================================
# 2. STANDARDISE COLUMN NAMES
# ==========================================

cleaned_df.columns = (
    cleaned_df.columns
    .str.strip()
    .str.lower()
)


# ==========================================
# 3. STANDARDISE TEXT VALUES
# ==========================================

text_columns = cleaned_df.select_dtypes(
    include=["str", "object"]
).columns

for column in text_columns:
    cleaned_df[column] = (
        cleaned_df[column]
        .str.strip()
    )


# ==========================================
# 4. CREATE QUALITY-REVIEW FLAGS
# ==========================================

# Identify repeated geometries
cleaned_df["geometry_repeat_flag"] = (
    cleaned_df["geom"].duplicated(keep=False)
)


# Identify tentative classification differences
expected_types = {
    "LV": "11KV",
    "MV": "33KV",
    "BOTH": "BOTH"
}

expected = cleaned_df["pline_name"].map(
    expected_types
)

cleaned_df["classification_review_flag"] = (
    expected.notna()
    & cleaned_df["pline_type"].notna()
    & (cleaned_df["pline_type"] != expected)
)


# Identify missing classifications
cleaned_df["missing_classification_flag"] = (
    cleaned_df["pline_name"].isna()
    | cleaned_df["pline_type"].isna()
)


# Identify missing line or pole conditions
cleaned_df["missing_condition_flag"] = (
    cleaned_df["pline_cond"].isna()
    | cleaned_df["pole_condi"].isna()
)


# Identify unusual substation description
cleaned_df["substation_review_flag"] = (
    cleaned_df["substation"]
    == "33kv TL runs on the LHS of the road"
)


# ==========================================
# 5. DISPLAY QUALITY-REVIEW RESULTS
# ==========================================

print("\nMV DATA CLEANING - QUALITY REVIEW")
print("=" * 60)

print("Total records:", len(cleaned_df))

review_columns = [
    "geometry_repeat_flag",
    "classification_review_flag",
    "missing_classification_flag",
    "missing_condition_flag",
    "substation_review_flag"
]

print("\nQUALITY FLAG SUMMARY")

for column in review_columns:
    print(
        column,
        ":",
        cleaned_df[column].sum()
    )


# ==========================================
# 6. VALIDATE THE WORKING DATASET
# ==========================================

print("\nDATASET VALIDATION")
print("=" * 60)

# Check record count
print("Original record count:", len(df))
print("Cleaned record count:", len(cleaned_df))

print(
    "Record count preserved:",
    len(df) == len(cleaned_df)
)


# Check original columns after standardisation
standardised_original_columns = (
    df.columns
    .str.strip()
    .str.lower()
)

original_columns_preserved = all(
    column in cleaned_df.columns
    for column in standardised_original_columns
)

print(
    "Original columns preserved:",
    original_columns_preserved
)


# Check exact duplicate rows
print(
    "Exact duplicate rows:",
    cleaned_df.duplicated().sum()
)


# Check total columns
print(
    "Total columns after cleaning:",
    len(cleaned_df.columns)
)


# Check missing values
print("\nMISSING VALUES AFTER CLEANING")
print(cleaned_df.isnull().sum())


# ==========================================
# 7. EXPORT THE CLEANED DATASET
# ==========================================

output_path = (
    "data/cleaned/mv_distribution_lines_cleaned.csv"
)

cleaned_df.to_csv(
    output_path,
    index=False
)

print("\nCLEANED DATASET EXPORTED SUCCESSFULLY")
print("File location:", output_path)


# ==========================================
# 8. VERIFY THE EXPORTED DATASET
# ==========================================

# Read the saved CSV back into Python
verified_df = pd.read_csv(output_path)

print("\nEXPORTED DATASET VERIFICATION")
print("=" * 60)

# Confirm exported dimensions
print("Exported rows:", len(verified_df))
print("Exported columns:", len(verified_df.columns))

# Confirm record count
print(
    "Record count preserved:",
    len(verified_df) == len(df)
)

# Confirm column names
print(
    "Column names preserved:",
    list(verified_df.columns) == list(cleaned_df.columns)
)

# Confirm exact duplicate rows
print(
    "Exact duplicate rows:",
    verified_df.duplicated().sum()
)

# Confirm quality flags survived export
print("\nEXPORTED QUALITY FLAG COUNTS")

for column in review_columns:
    print(
        column,
        ":",
        verified_df[column].sum()
    )

# Check missing values in exported dataset
print("\nMISSING VALUES IN EXPORTED DATASET")
print(verified_df.isnull().sum())


# ==========================================
# 9. COMPLETION MESSAGE
# ==========================================

print("\n" + "=" * 60)
print("MV DATA CLEANING COMPLETED")
print("VALIDATION AND EXPORT VERIFICATION COMPLETED")
print("=" * 60)
