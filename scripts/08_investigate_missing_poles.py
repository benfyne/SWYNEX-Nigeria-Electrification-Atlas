import pandas as pd

# Load the original dataset
df = pd.read_csv(
    "data/raw/nea-mv-distribution-lines-rivers.csv"
)

# Select records with missing pole conditions
missing_poles = df[df["pole_condi"].isnull()]

print("\nMISSING POLE CONDITIONS")
print("-" * 50)

print("Number of records:", len(missing_poles))

print(
    missing_poles[
        ["FID", "pline_name", "pline_type",
         "pole_type", "pole_condi"]
    ].to_string(index=False)
)