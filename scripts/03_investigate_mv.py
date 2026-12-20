import pandas as pd

# Load original dataset
df = pd.read_csv(
    "data/raw/nea-mv-distribution-lines-rivers.csv"
)

# 1. Investigate repeated geometries
repeated = df[df["geom"].duplicated(keep=False)].copy()

print("\nREPEATED GEOMETRIES")
print("-" * 50)

print("Number of records involved:", len(repeated))

print(
    repeated[
        ["FID", "pline_name", "pline_type",
         "pline_cond", "pole_type", "pole_condi"]
    ].to_string(index=False)
)

# 2. Examine the relationship between line name and type
print("\nLINE CLASSIFICATION")
print("-" * 50)

print(pd.crosstab(
    df["pline_name"],
    df["pline_type"],
    dropna=False
))

# 3. Examine the two recorded voltage values
print("\nRECORDED VOLTAGE VALUES")
print("-" * 50)

print(df["voltage_kv"].value_counts(dropna=False))
