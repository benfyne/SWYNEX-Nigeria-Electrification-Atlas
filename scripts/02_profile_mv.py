import pandas as pd

# Load the MV distribution dataset
file_path = "data/raw/nea-mv-distribution-lines-rivers.csv"
df = pd.read_csv(file_path)

# Display all columns
pd.set_option("display.max_columns", None)
pd.set_option("display.width", 150)

print("\nDATASET OVERVIEW")
print("-" * 50)

print("Shape:", df.shape)
print("\nData types:")
print(df.dtypes)

# Missing value analysis
print("\nMISSING VALUE ANALYSIS")
print("-" * 50)

missing = pd.DataFrame({
    "Missing Values": df.isnull().sum(),
    "Missing Percentage": (df.isnull().mean() * 100).round(2)
})

print(missing)

# Duplicate analysis
print("\nDUPLICATE ANALYSIS")
print("-" * 50)

print("Exact duplicate rows:", df.duplicated().sum())
print("Repeated FID values:", df["FID"].duplicated().sum())
print("Repeated geometries:", df["geom"].duplicated().sum())

# Unique values in selected columns
print("\nUNIQUE VALUES")
print("-" * 50)

for column in ["pline_name", "pline_type", "pline_cond",
               "pole_type", "pole_condi", "substation",
               "operator", "voltage", "voltage_kv"]:

    print(f"\n{column}:")
    print(df[column].value_counts(dropna=False).head(10))