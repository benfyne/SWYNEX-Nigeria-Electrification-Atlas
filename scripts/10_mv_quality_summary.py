
import pandas as pd

# ==========================================
# 1. LOAD THE ORIGINAL DATASET
# ==========================================

df = pd.read_csv(
    "data/raw/nea-mv-distribution-lines-rivers.csv"
)


# ==========================================
# 2. CHECK EXPECTED CLASSIFICATIONS
# ==========================================

expected_types = {
    "LV": "11KV",
    "MV": "33KV",
    "BOTH": "BOTH"
}

expected = df["pline_name"].map(expected_types)

# Identify classification differences for review
classification_flags = (
    expected.notna() &
    df["pline_type"].notna() &
    (df["pline_type"] != expected)
).sum()


# ==========================================
# 3. CREATE QUALITY SUMMARY
# ==========================================

quality_summary = pd.DataFrame({

    "Quality Check": [
        "Missing line conditions",
        "Missing pole conditions",
        "Missing classifications",
        "Repeated geometries",
        "Classification review flags"
    ],

    "Affected Records": [
        df["pline_cond"].isnull().sum(),

        df["pole_condi"].isnull().sum(),

        (
            df["pline_name"].isnull() |
            df["pline_type"].isnull()
        ).sum(),

        df["geom"].duplicated(keep=False).sum(),

        classification_flags
    ]

})


# ==========================================
# 4. DISPLAY QUALITY SUMMARY
# ==========================================

print("\nMV DISTRIBUTION LINES QUALITY SUMMARY")
print("=" * 50)

print("Total records:", len(df))

print("\n", quality_summary.to_string(index=False))

print("\n" + "=" * 50)
print("QUALITY ASSESSMENT COMPLETED")
