import pandas as pd

# Load the original dataset
df = pd.read_csv(
    "data/raw/nea-mv-distribution-lines-rivers.csv"
)

# Find records with missing line conditions
missing_line_condition = df[df["pline_cond"].isnull()]

print("\nMISSING LINE CONDITIONS")
print("-" * 50)

print("Number of records:", len(missing_line_condition))

print(
    missing_line_condition[
        ["FID", "pline_name", "pline_type", "pline_cond"]
    ].to_string(index=False)
)