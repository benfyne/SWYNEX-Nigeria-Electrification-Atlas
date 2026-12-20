
import pandas as pd

# ==========================================
# 1. LOAD THE ORIGINAL HV DATASET
# ==========================================

input_file = "data/raw/nea-hv-transmission-lines-rivers.csv"

df = pd.read_csv(input_file)

print("\nORIGINAL HV DATASET")
print("=" * 60)
print("Rows:", len(df))
print("Columns:", len(df.columns))


# ==========================================
# 2. CREATE A WORKING COPY
# ==========================================

cleaned_df = df.copy()


# ==========================================
# 3. STANDARDISE COLUMN NAMES
# ==========================================

cleaned_df.columns = (
    cleaned_df.columns
    .str.strip()
    .str.lower()
)


# ==========================================
# 4. CLEAN TEXT SPACING
# ==========================================

text_columns = cleaned_df.select_dtypes(
    include=["str"]
).columns

for column in text_columns:
    cleaned_df[column] = cleaned_df[column].apply(
        lambda value: value.strip()
        if isinstance(value, str)
        else value
    )


# ==========================================
# 5. CREATE GEOMETRY REVIEW FLAG
# ==========================================

cleaned_df["geometry_repeat_flag"] = (
    cleaned_df["geom"].duplicated(keep=False)
)


# ==========================================
# 6. VALIDATE THE CLEANED DATA
# ==========================================

print("\nCLEANING VALIDATION")
print("=" * 60)

print("Original row count:", len(df))
print("Cleaned row count:", len(cleaned_df))

print(
    "Record count preserved:",
    len(df) == len(cleaned_df)
)

print(
    "Original columns preserved:",
    list(df.columns.str.strip().str.lower())
    == list(cleaned_df.columns[:len(df.columns)])
)

print(
    "Exact duplicate rows:",
    cleaned_df.duplicated().sum()
)

print(
    "Repeated geometry flags:",
    cleaned_df["geometry_repeat_flag"].sum()
)

print("\nMissing values after cleaning:")

print(
    cleaned_df.isna().sum().to_string()
)


# ==========================================
# 7. EXPORT THE CLEANED DATASET
# ==========================================

output_file = (
    "data/cleaned/"
    "hv_transmission_lines_cleaned.csv"
)

cleaned_df.to_csv(output_file, index=False)

print("\nCleaned dataset exported to:")
print(output_file)


# ==========================================
# 8. READ BACK AND VERIFY THE EXPORTED FILE
# ==========================================

verified_df = pd.read_csv(output_file)

print("\nEXPORTED FILE VERIFICATION")
print("=" * 60)

print("Exported rows:", len(verified_df))
print("Exported columns:", len(verified_df.columns))

print(
    "Exported row count correct:",
    len(verified_df) == len(df)
)

print(
    "Exported column count correct:",
    len(verified_df.columns) == len(cleaned_df.columns)
)

print(
    "Exported exact duplicates:",
    verified_df.duplicated().sum()
)

print(
    "Exported repeated geometry flags:",
    verified_df["geometry_repeat_flag"].sum()
)

print(
    "Exported missing values:",
    verified_df.isna().sum().sum()
)


# ==========================================
# 9. COMPLETION MESSAGE
# ==========================================

print("\n" + "=" * 60)
print("HV DATA CLEANING COMPLETED")
print("VALIDATION AND EXPORT VERIFICATION COMPLETED")
print("=" * 60)
