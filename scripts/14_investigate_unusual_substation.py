
import pandas as pd

# Load the original dataset
df = pd.read_csv(
    "data/raw/nea-mv-distribution-lines-rivers.csv"
)

# Find the unusual substation entry
unusual_record = df[
    df["substation"] == "33kv TL runs on the LHS of the road"
]

print("\nUNUSUAL SUBSTATION ENTRY")
print("=" * 60)

print("Number of records:", len(unusual_record))

print("\nComplete record:")

print(unusual_record.to_string(index=False))

print("\n" + "=" * 60)
print("INVESTIGATION COMPLETED")
