
import pandas as pd

# Load the original dataset
df = pd.read_csv(
    "data/raw/nea-mv-distribution-lines-rivers.csv"
)

# Display all records with substation information
substations = df[df["substation"].notna()]

print("\nSUBSTATION RECORDS")
print("=" * 60)

print("Records with substation information:", len(substations))

print(
    substations[
        ["FID", "pline_name", "pline_type",
         "pline_cond", "substation"]
    ].to_string(index=False)
)

print("\nSUBSTATION VALUE COUNTS")
print("-" * 60)

print(substations["substation"].value_counts().to_string())

