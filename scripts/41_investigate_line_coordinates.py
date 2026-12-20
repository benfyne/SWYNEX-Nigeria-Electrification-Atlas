
# ============================================================
# NIGERIA ELECTRIFICATION ATLAS
# GEOPANDAS LESSON 3
# INVESTIGATING LINE COORDINATES
# ============================================================

import pandas as pd
import geopandas as gpd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATASETS = {
    "MV Distribution Lines":
        PROJECT_DIR / "data" / "cleaned" / "mv_distribution_lines_cleaned.csv",

    "HV Transmission Lines":
        PROJECT_DIR / "data" / "cleaned" / "hv_transmission_lines_cleaned.csv"
}

# Known mini-grid coordinate extent for comparison
MINIGRID_FILE = (
    PROJECT_DIR / "data" / "cleaned" / "minigrids_cleaned.csv"
)

mini = pd.read_csv(MINIGRID_FILE)

mini_gdf = gpd.GeoDataFrame(
    mini,
    geometry=gpd.points_from_xy(mini["lon"], mini["lat"]),
    crs="EPSG:4326"
)

print("\nMINI-GRID REFERENCE COORDINATES")
print("-" * 60)
print("Longitude and latitude bounds:")
print(mini_gdf.total_bounds)

# ------------------------------------------------------------
# INVESTIGATE EACH LINE DATASET
# ------------------------------------------------------------

for name, file_path in DATASETS.items():

    print("\n" + "=" * 65)
    print(name)
    print("=" * 65)

    df = pd.read_csv(file_path)

    geometry = gpd.GeoSeries.from_wkt(
        df["geom"],
        on_invalid="ignore"
    )

    gdf = gpd.GeoDataFrame(
        df,
        geometry=geometry
    )

    # Original coordinate bounds
    bounds = gdf.total_bounds

    print("\nOriginal coordinate bounds:")
    print(f"Minimum X: {bounds[0]}")
    print(f"Minimum Y: {bounds[1]}")
    print(f"Maximum X: {bounds[2]}")
    print(f"Maximum Y: {bounds[3]}")

    # Hypothetical bounds if X and Y were reversed
    print("\nHypothetical bounds after swapping X and Y:")
    print(f"Minimum longitude: {bounds[1]}")
    print(f"Minimum latitude: {bounds[0]}")
    print(f"Maximum longitude: {bounds[3]}")
    print(f"Maximum latitude: {bounds[2]}")

    # Inspect sample records
    print("\nSample records:")

    if name == "MV Distribution Lines":

        columns = [
            col for col in ["FID", "pline_name", "pline_type"]
            if col in df.columns
        ]

    else:

        columns = [
            col for col in ["FID", "name", "volt", "km"]
            if col in df.columns
        ]

    sample = df[columns].head(5).copy()

    sample["first_coordinate"] = [
        geometry.iloc[i].geoms[0].coords[0]
        for i in range(min(5, len(geometry)))
    ]

    print(sample.to_string(index=False))

print("\nCoordinate investigation completed.")
print("No original geometries have been modified.")

