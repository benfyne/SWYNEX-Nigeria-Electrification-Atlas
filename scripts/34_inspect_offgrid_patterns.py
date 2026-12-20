
import pandas as pd
from pathlib import Path

# ==========================================
# OFF-GRID SETTLEMENT SURVEY: PATTERN REVIEW
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "cleaned" / "offgrid_settlement_survey_cleaned.csv"

df = pd.read_csv(DATA_PATH)

print("\nOFF-GRID SETTLEMENT SURVEY: PATTERN REVIEW")
print("=" * 60)

# 1. Generator usage percentages
print("\n1. HOUSEHOLD GENERATOR USAGE")
print("-" * 40)

column = "households_with_genset_percentage"

print(df[column].value_counts(dropna=False).to_string())

print("\n2. BUSINESS GENERATOR USAGE")
print("-" * 40)

column = "businesses_with_genset_percentage"

print(df[column].value_counts(dropna=False).to_string())

# 3. Grid presence and functionality by LGA
print("\n3. GRID PRESENCE BY LGA")
print("-" * 40)

print(pd.crosstab(
    df["lga_name"],
    df["grid_presence"],
    margins=True
).to_string())

print("\n4. GRID FUNCTIONALITY BY LGA")
print("-" * 40)

print(pd.crosstab(
    df["lga_name"],
    df["grid_functionality"],
    margins=True
).to_string())

# 5. Investigate suspicious grid year
print("\n5. GRID YEAR BUILT REVIEW")
print("-" * 40)

print(
    df.loc[
        df["grid_year_built"].notna(),
        ["community_name", "lga_name", "grid_year_built"]
    ].sort_values("grid_year_built").to_string(index=False)
)

# 6. Inspect unusually high infrastructure counts
print("\n6. HIGH INFRASTRUCTURE COUNTS")
print("-" * 40)

review_columns = [
    "count_commercial_barber_beauty_salon",
    "count_commercial_tailor_dressmaker",
    "count_commercial_shop_kiosk",
    "count_craft_welder",
    "count_craft_bike_repair",
    "count_craft_generator_repair",
    "count_craft_carpenter"
]

for column in review_columns:
    print(f"\n{column}")

    print(
        df[["community_name", "lga_name", column]]
        .sort_values(column, ascending=False)
        .head(5)
        .to_string(index=False)
    )

# 7. Fuel price review
print("\n7. FUEL PRICE SUMMARY")
print("-" * 40)

fuel_columns = [
    "petrol_price_ngn_per_litre",
    "diesel_price_ngn_per_litre",
    "kerosene_price_ngn_per_litre"
]

print(df[fuel_columns].describe().round(2).to_string())

print("\n" + "=" * 60)
print("PATTERN REVIEW COMPLETED")
print("=" * 60)
