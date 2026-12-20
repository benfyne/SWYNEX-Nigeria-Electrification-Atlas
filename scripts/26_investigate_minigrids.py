
import pandas as pd

df = pd.read_csv("data/raw/nea-minigrids-rivers.csv")

print("\nMINI-GRID DATA INVESTIGATION")
print("=" * 60)

print("\n1. ALL FOUR RECORDS")
print(df.to_string(index=False))

print("\n2. CATEGORICAL VALUES")

for column in [
    "lga_name",
    "power_system",
    "status",
    "fund_type",
    "project",
    "owner",
    "condition",
    "located"
]:
    print(f"\n{column}")
    print(df[column].value_counts(dropna=False).to_string())

print("\n3. NUMERIC SUMMARY")
print(df[[
    "lat",
    "lon",
    "power_kw",
    "number_of_connections"
]].describe().to_string())

print("\n4. DUPLICATE CHECK")
print("Exact duplicate rows:", df.duplicated().sum())
print("Duplicate FIDs:", df["FID"].duplicated().sum())
print("Duplicate communities:", df["community"].duplicated().sum())

print("\n5. COORDINATE CHECK")
print(df[["community", "lat", "lon", "geom"]].to_string(index=False))

print("\nINVESTIGATION COMPLETED")
