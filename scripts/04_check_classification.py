import pandas as pd

df = pd.read_csv(
    "data/raw/nea-mv-distribution-lines-rivers.csv"
)

# Expected classification relationships
expected_types = {
    "LV": "11KV",
    "MV": "33KV",
    "BOTH": "BOTH"
}

# Identify records that do not match
expected = df["pline_name"].map(expected_types)

mismatches = df[
    expected.notna() &
    (df["pline_type"] != expected)
]

print("\nCLASSIFICATION MISMATCHES")
print("-" * 50)

print("Number of mismatches:", len(mismatches))

print(
    mismatches[
        ["FID", "pline_name", "pline_type", "pline_cond"]
    ].to_string(index=False)
)

# Identify missing classification values
print("\nMISSING CLASSIFICATIONS")
print("-" * 50)

missing = df[
    df["pline_name"].isna() |
    df["pline_type"].isna()
]

print("Number of affected records:", len(missing))

print(
    missing[
        ["FID", "pline_name", "pline_type"]
    ].to_string(index=False)
)
