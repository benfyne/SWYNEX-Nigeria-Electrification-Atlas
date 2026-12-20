
# ============================================================
# NIGERIA ELECTRIFICATION ATLAS
# GEOPANDAS LESSON 3
# INSPECTING ELECTRICITY LINE GEOMETRIES
# ============================================================

import pandas as pd
import geopandas as gpd
from pathlib import Path

# ------------------------------------------------------------
# 1. PROJECT PATHS
# ------------------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

MV_FILE = (
    PROJECT_DIR
    / "data"
    / "cleaned"
    / "mv_distribution_lines_cleaned.csv"
)

HV_FILE = (
    PROJECT_DIR
    / "data"
    / "cleaned"
    / "hv_transmission_lines_cleaned.csv"
)

# ------------------------------------------------------------
# 2. FUNCTION TO INSPECT EACH DATASET
# ------------------------------------------------------------

def inspect_line_dataset(file_path, dataset_name):

    print("\n" + "=" * 65)
    print(dataset_name)
    print("=" * 65)

    # Load CSV
    df = pd.read_csv(file_path)

    print("\nOriginal dataset shape:")
    print(df.shape)

    print("\nOriginal columns:")
    print(df.columns.tolist())

    # Check geometry column
    if "geom" not in df.columns:
        raise ValueError(
            f"'geom' column not found in {dataset_name}"
        )

    # Inspect original WKT
    print("\nSample original geometry:")
    print(df["geom"].head(2).to_string(index=False))

    # Convert WKT text into geometry objects
    geometry = gpd.GeoSeries.from_wkt(
        df["geom"],
        on_invalid="ignore"
    )

    # Create GeoDataFrame
    gdf = gpd.GeoDataFrame(
        df,
        geometry=geometry
    )

    # --------------------------------------------------------
    # 3. INSPECT GEOMETRY TYPES
    # --------------------------------------------------------

    print("\nGeometry types:")
    print(gdf.geom_type.value_counts(dropna=False))

    # --------------------------------------------------------
    # 4. INSPECT GEOMETRY QUALITY
    # --------------------------------------------------------

    print("\nGeometry quality:")

    print(
        "Missing geometries:",
        gdf.geometry.isna().sum()
    )

    print(
        "Empty geometries:",
        gdf.geometry.is_empty.sum()
    )

    print(
        "Invalid geometries:",
        (~gdf.geometry.is_valid).sum()
    )

    # --------------------------------------------------------
    # 5. INSPECT GEOGRAPHICAL BOUNDARIES
    # --------------------------------------------------------

    print("\nGeometry boundaries:")
    print(gdf.total_bounds)

    # --------------------------------------------------------
    # 6. INSPECT CRS
    # --------------------------------------------------------

    print("\nCoordinate Reference System:")
    print(gdf.crs)

    # --------------------------------------------------------
    # 7. DISPLAY GEOMETRY SUMMARY
    # --------------------------------------------------------

    print("\nGeometry summary:")
    print(
        gdf[["geom", "geometry"]]
        .head(2)
        .to_string(index=False)
    )

    return gdf


# ------------------------------------------------------------
# 8. INSPECT MV DISTRIBUTION LINES
# ------------------------------------------------------------

mv_gdf = inspect_line_dataset(
    MV_FILE,
    "MV DISTRIBUTION LINES"
)

# ------------------------------------------------------------
# 9. INSPECT HV TRANSMISSION LINES
# ------------------------------------------------------------

hv_gdf = inspect_line_dataset(
    HV_FILE,
    "HV TRANSMISSION LINES"
)

# ------------------------------------------------------------
# 10. FINAL SUMMARY
# ------------------------------------------------------------

print("\n" + "=" * 65)
print("FINAL SUMMARY")
print("=" * 65)

print("MV records:", len(mv_gdf))
print("HV records:", len(hv_gdf))

print("\nBoth datasets have been converted into GeoDataFrames.")
print("CRS has intentionally not been assigned.")
print("Geometry inspection completed.")
