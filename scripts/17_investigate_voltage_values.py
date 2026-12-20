
import pandas as pd

# Load the original dataset
df = pd.read_csv(
    "data/raw/nea-mv-distribution-lines-rivers.csv"
)

# Select records with recorded voltage values
voltage_records = df[df["voltage_kv"].notna()]

print("\nRECORDED VOLTAGE VALUES")
print("=" * 60)

print("Number of records:", len(voltage_records))

print(
    voltage_records[
        [
            "FID",
            "pline_name",
            "pline_type",
            "pline_cond",
            "substation",
            "voltage_kv"
        ]
    ].to_string(index=False)
)

print("\n" + "=" * 60)
print("VOLTAGE INVESTIGATION COMPLETED")
