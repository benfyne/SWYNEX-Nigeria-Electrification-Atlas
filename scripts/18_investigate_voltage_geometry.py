
import pandas as pd

# Load the original dataset
df = pd.read_csv(
    "data/raw/nea-mv-distribution-lines-rivers.csv"
)

# Select the two records with recorded voltage values
voltage_records = df[df["voltage_kv"].notna()].copy()

print("\nVOLTAGE RECORD GEOMETRY REVIEW")
print("=" * 60)

for _, record in voltage_records.iterrows():

    print("\nFID:", record["FID"])

    print("Voltage (kV):", record["voltage_kv"])

    print("Geometry length:", len(record["geom"]))

    print("Geometry preview:", record["geom"][:150])

# Compare their geometries
if len(voltage_records) == 2:

    first_geometry = voltage_records.iloc[0]["geom"]
    second_geometry = voltage_records.iloc[1]["geom"]

    print("\nGEOMETRY COMPARISON")
    print("Identical geometries:", first_geometry == second_geometry)

print("\n" + "=" * 60)
print("GEOMETRY INVESTIGATION COMPLETED")
