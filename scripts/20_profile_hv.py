
import pandas as pd

# ==========================================
# 1. LOAD THE HV DATASET
# ==========================================

df = pd.read_csv(
    "data/raw/nea-hv-transmission-lines-rivers.csv"
)


# ==========================================
# 2. BASIC DATASET INFORMATION
# ==========================================

print("\nHV TRANSMISSION LINES - DATA PROFILE")
print("=" * 60)

print("Number of records:", len(df))
print("Number of columns:", len(df.columns))

print("\nCOLUMN NAMES")
print(df.columns.tolist())

print("\nDATA TYPES")
print(df.dtypes)


# ==========================================
# 3. PREVIEW THE DATA
# ==========================================

print("\nFIRST FIVE RECORDS")
print(df.head().to_string())


# ==========================================
# 4. MISSING VALUE ANALYSIS
# ==========================================

print("\nMISSING VALUES")
print(df.isnull().sum())


# ==========================================
# 5. DUPLICATE ANALYSIS
# ==========================================

print("\nDUPLICATE ANALYSIS")

print(
    "Exact duplicate rows:",
    df.duplicated().sum()
)

print(
    "Repeated FID values:",
    df["FID"].duplicated().sum()
)

print(
    "Repeated geometry values:",
    df["geom"].duplicated().sum()
)


# ==========================================
# 6. NUMERICAL COLUMN SUMMARY
# ==========================================

print("\nNUMERICAL COLUMN SUMMARY")

print(
    df[["volt", "km"]].describe()
)


# ==========================================
# 7. UNIQUE VALUE ANALYSIS
# ==========================================

print("\nUNIQUE TRANSMISSION LINE NAMES")

print(df["name"].value_counts(dropna=False))


print("\nUNIQUE VOLTAGE VALUES")

print(df["volt"].value_counts(dropna=False))


# ==========================================
# 8. COMPLETION MESSAGE
# ==========================================

print("\n" + "=" * 60)
print("HV DATASET PROFILING COMPLETED")
