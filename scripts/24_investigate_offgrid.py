
import pandas as pd

# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv(
    "data/raw/nea-offgrid-settlement-survey-rivers.csv"
)

print("\nOFF-GRID DATA INVESTIGATION")
print("=" * 70)


# ==========================================
# 2. INVESTIGATE GRID YEARS
# ==========================================

print("\n1. GRID YEAR INVESTIGATION")
print("=" * 70)

print(
    df[
        ["FID", "community_name", "grid_presence", "grid_year_built"]
    ].to_string(index=False)
)

print("\nUnique grid years:")

print(
    sorted(
        df["grid_year_built"].dropna().unique()
    )
)


# ==========================================
# 3. COMPLETELY EMPTY COLUMNS
# ==========================================

print("\n2. COMPLETELY EMPTY COLUMNS")
print("=" * 70)

empty_columns = [
    column
    for column in df.columns
    if df[column].isna().all()
]

print("Number of completely empty columns:", len(empty_columns))

for column in empty_columns:
    print(column)


# ==========================================
# 4. GRID INFRASTRUCTURE INVESTIGATION
# ==========================================

print("\n3. GRID INFRASTRUCTURE")
print("=" * 70)

grid_columns = [
    "community_name",
    "grid_presence",
    "grid_voltage",
    "grid_structure_presence",
    "grid_poles_presence",
    "grid_cable_presence",
    "grid_transformer_presence",
    "grid_functionality",
    "grid_year_built"
]

print(
    df[grid_columns].to_string(index=False)
)


# ==========================================
# 5. GRID PRESENCE COUNTS
# ==========================================

print("\n4. GRID PRESENCE SUMMARY")
print("=" * 70)

print(
    df["grid_presence"]
    .value_counts(dropna=False)
    .to_string()
)


# ==========================================
# 6. CROP DESCRIPTION INVESTIGATION
# ==========================================

print("\n5. CROP DESCRIPTION VALUES")
print("=" * 70)

crop_columns = [
    column
    for column in df.columns
    if column.startswith("crop_cultivated_")
]

for column in crop_columns:

    print(f"\n{column}")

    print(
        df[column]
        .value_counts(dropna=False)
        .to_string()
    )


# ==========================================
# 7. INCOME SOURCE INVESTIGATION
# ==========================================

print("\n6. INCOME SOURCE VALUES")
print("=" * 70)

income_columns = [
    "income_source_primary",
    "income_source_secondary",
    "income_source_third",
    "income_source_fourth"
]

for column in income_columns:

    print(f"\n{column}")

    print(
        df[column]
        .value_counts(dropna=False)
        .to_string()
    )


# ==========================================
# 8. PERCENTAGE FIELD INVESTIGATION
# ==========================================

print("\n7. GENERATOR PERCENTAGE FIELDS")
print("=" * 70)

percentage_columns = [
    "households_with_genset_percentage",
    "businesses_with_genset_percentage"
]

for column in percentage_columns:

    print(f"\n{column}")

    print(
        df[column]
        .value_counts(dropna=False)
        .to_string()
    )


# ==========================================
# 9. UNUSUAL NUMERIC VALUES
# ==========================================

print("\n8. NUMERIC VALUE INVESTIGATION")
print("=" * 70)

numeric_columns = [
    "grid_year_built",
    "petrol_price_ngn_per_litre",
    "diesel_price_ngn_per_litre",
    "kerosene_price_ngn_per_litre",
    "distance_to_nearest_petrol_station_km",
    "building_count",
    "grid_dist_km"
]

print(
    df[numeric_columns].describe().to_string()
)


# ==========================================
# 10. COMMUNITY NAME DUPLICATES
# ==========================================

print("\n9. COMMUNITY NAME CHECK")
print("=" * 70)

print(
    "Repeated community names:",
    df["community_name"].duplicated().sum()
)


# ==========================================
# 11. GEOGRAPHICAL COORDINATES
# ==========================================

print("\n10. GEOGRAPHICAL COORDINATE CHECK")
print("=" * 70)

print(
    df[
        ["FID", "community_name", "geom"]
    ].to_string(index=False)
)


# ==========================================
# 12. COMPLETION
# ==========================================

print("\n" + "=" * 70)
print("OFF-GRID DATA INVESTIGATION COMPLETED")
print("=" * 70)
