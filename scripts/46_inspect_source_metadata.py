
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

FILES = {
    "MV Distribution Lines": "nea-mv-distribution-lines-rivers.csv",
    "HV Transmission Lines": "nea-hv-transmission-lines-rivers.csv",
    "Mini-grids": "nea-minigrids-rivers.csv",
    "Off-grid Settlement Survey": "nea-offgrid-settlement-survey-rivers.csv"
}

for name, filename in FILES.items():

    path = PROJECT_DIR / "data" / "raw" / filename

    print("\n" + "=" * 65)
    print(name)
    print("=" * 65)

    if not path.exists():
        print("File not found:", path)
        continue

    df = pd.read_csv(path)

    print("Filename:", filename)
    print("Rows:", len(df))
    print("Columns:", len(df.columns))

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst two records:")
    print(df.head(2).to_string(index=False))

    metadata_columns = [
        col for col in df.columns
        if any(word in col.lower() for word in [
            "crs", "projection", "coordinate", "source",
            "datum", "epsg", "reference"
        ])
    ]

    print("\nPotential metadata columns:")
    print(metadata_columns if metadata_columns else "None found")

print("\nSource metadata inspection completed.")
