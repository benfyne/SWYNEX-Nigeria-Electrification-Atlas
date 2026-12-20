import pandas as pd

# Load original dataset
df = pd.read_csv(
    "data/raw/nea-mv-distribution-lines-rivers.csv"
)

# Flag repeated geometries
df["geometry_repeat_flag"] = df["geom"].duplicated(
    keep=False
)

# Define expected classification relationships
expected_types = {
    "LV": "11KV",
    "MV": "33KV",
    "BOTH": "BOTH"
}

expected = df["pline_name"].map(expected_types)

# Flag classification mismatches for review
df["classification_review_flag"] = (
    expected.notna() &
    df["pline_type"].notna() &
    (df["pline_type"] != expected)
)

# Flag missing classifications
df["missing_classification_flag"] = (
    df["pline_name"].isna() |
    df["pline_type"].isna()
)

# Flag missing infrastructure conditions
df["missing_condition_flag"] = (
    df["pline_cond"].isna() |
    df["pole_condi"].isna()
)

# Save the review dataset
output_path = (
    "data/cleaned/mv_distribution_lines_quality_review.csv"
)

df.to_csv(output_path, index=False)

# Display results
print("QUALITY FLAGS CREATED")
print("-" * 50)

for column in [
    "geometry_repeat_flag",
    "classification_review_flag",
    "missing_classification_flag",
    "missing_condition_flag"
]:
    print(f"{column}: {df[column].sum()} records")

print("\nOriginal records:", 2718)
print("Review dataset records:", len(df))
print("\nSaved to:", output_path)