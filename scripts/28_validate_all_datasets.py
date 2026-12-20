
import pandas as pd
from pathlib import Path

datasets = {
    "MV distribution lines": (
        "data/raw/nea-mv-distribution-lines-rivers.csv",
        "data/cleaned/mv_distribution_lines_cleaned.csv"
    ),
    "HV transmission lines": (
        "data/raw/nea-hv-transmission-lines-rivers.csv",
        "data/cleaned/hv_transmission_lines_cleaned.csv"
    ),
    "Off-grid settlement survey": (
        "data/raw/nea-offgrid-settlement-survey-rivers.csv",
        "data/cleaned/offgrid_settlement_survey_cleaned.csv"
    ),
    "Mini-grids": (
        "data/raw/nea-minigrids-rivers.csv",
        "data/cleaned/minigrids_cleaned.csv"
    )
}

results = []

print("\nPROJECT-WIDE DATA VALIDATION")
print("=" * 65)

for name, (raw_path, clean_path) in datasets.items():

    raw = pd.read_csv(raw_path)
    clean = pd.read_csv(clean_path)

    # Remove accidental spaces around column names for comparison
    clean.columns = clean.columns.str.strip()

    missing_columns = [
        column for column in raw.columns
        if column not in clean.columns
    ]

    row_match = len(raw) == len(clean)
    columns_match = len(missing_columns) == 0

    if columns_match:
        missing_match = raw.isna().sum().equals(
            clean[raw.columns].isna().sum()
        )
    else:
        missing_match = False

    passed = row_match and columns_match and missing_match

    results.append({
        "dataset": name,
        "raw_rows": len(raw),
        "cleaned_rows": len(clean),
        "raw_columns": len(raw.columns),
        "cleaned_columns": len(clean.columns),
        "row_count_match": row_match,
        "original_columns_preserved": columns_match,
        "missing_values_preserved": missing_match,
        "validation": "PASS" if passed else "REVIEW"
    })

    print(f"\n{name}")
    print("Rows match:", row_match)
    print("Original columns preserved:", columns_match)
    print("Missing values preserved:", missing_match)

    if missing_columns:
        print("Missing original columns:", missing_columns)

    print("Result:", "PASS" if passed else "REVIEW")

summary = pd.DataFrame(results)

summary.to_csv(
    "data/cleaned/project_validation_summary.csv",
    index=False
)

print("\n" + "=" * 65)
print(
    "OVERALL RESULT:",
    "PASS" if (summary["validation"] == "PASS").all()
    else "REVIEW"
)

print("\nValidation summary saved:")
print("data/cleaned/project_validation_summary.csv")
