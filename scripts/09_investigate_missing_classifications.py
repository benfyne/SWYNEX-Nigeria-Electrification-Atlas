import pandas as pd

# Load the original dataset
df = pd.read_csv(
    "data/raw/nea-mv-distribution-lines-rivers.csv"
)

# Find records with missing classifications
missing_classifications = df[
    df["pline_name"].isnull() |
    df["pline_type"].isnull()
]

print("\nMISSING LINE CLASSIFICATIONS")
print("-" * 50)

print("Number of records:", len(missing_classifications))

print(
    missing_classifications[
        ["FID", "pline_name", "pline_type", "pline_cond"]
    ].to_string(index=False)
)