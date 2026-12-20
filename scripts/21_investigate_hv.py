
import pandas as pd

# ==========================================
# 1. LOAD THE HV DATASET
# ==========================================

df = pd.read_csv(
    "data/raw/nea-hv-transmission-lines-rivers.csv"
)


# ==========================================
# 2. INVESTIGATE REPEATED GEOMETRIES
# ==========================================

print("\nHV REPEATED GEOMETRY INVESTIGATION")
print("=" * 65)

repeated_geometry = df[
    df["geom"].duplicated(keep=False)
].copy()

print(
    "Records involved in repeated geometries:",
    len(repeated_geometry)
)

print("\nREPEATED GEOMETRY RECORDS")

print(
    repeated_geometry[
        ["FID", "name", "volt", "km"]
    ].to_string(index=False)
)


# ==========================================
# 3. GROUP RECORDS BY GEOMETRY
# ==========================================

print("\nGEOMETRY GROUP DETAILS")

geometry_groups = (
    repeated_geometry
    .groupby("geom")
    .agg(
        record_count=("FID", "count"),
        line_names=("name", lambda x: list(x)),
        voltage_values=("volt", lambda x: list(x)),
        distances_km=("km", lambda x: list(x))
    )
    .reset_index(drop=True)
)

print(geometry_groups.to_string(index=False))


# ==========================================
# 4. INVESTIGATE VOLTAGE CONSISTENCY
# ==========================================

print("\nVOLTAGE CONSISTENCY CHECK")
print("=" * 65)

df["name_voltage"] = (
    df["name"]
    .str.extract(r"^(132|330)")
    [0]
)

df["record_voltage"] = (
    df["volt"]
    .str.extract(r"^(132|330)")
    [0]
)

df["voltage_review_flag"] = (
    df["name_voltage"] != df["record_voltage"]
)

print(
    df[
        ["FID", "name", "volt", "name_voltage",
         "record_voltage", "voltage_review_flag"]
    ].to_string(index=False)
)

print(
    "\nVoltage inconsistencies:",
    df["voltage_review_flag"].sum()
)


# ==========================================
# 5. INVESTIGATE DISTANCE VALUES
# ==========================================

print("\nDISTANCE QUALITY CHECK")
print("=" * 65)

print("Missing distances:", df["km"].isna().sum())
print("Zero distances:", (df["km"] == 0).sum())
print("Negative distances:", (df["km"] < 0).sum())

print("\nDISTANCE VALUES IN ASCENDING ORDER")

print(
    df[["FID", "name", "km"]]
    .sort_values("km")
    .to_string(index=False)
)


# ==========================================
# 6. INVESTIGATE GEOMETRY VALUES
# ==========================================

print("\nGEOMETRY INFORMATION")
print("=" * 65)

print(
    "Missing geometries:",
    df["geom"].isna().sum()
)

print(
    "Geometry types:"
)

print(
    df["geom"]
    .str.extract(r"^([A-Z]+)")[0]
    .value_counts(dropna=False)
)

print("\nGEOMETRY STRING LENGTHS")

print(
    df["geom"]
    .str.len()
    .describe()
)


# ==========================================
# 7. COMPLETION MESSAGE
# ==========================================

print("\n" + "=" * 65)
print("HV DATA INVESTIGATION COMPLETED")
