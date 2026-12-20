
# ============================================================
# NIGERIA ELECTRIFICATION ATLAS
# GEOPANDAS LESSON 1
# CREATING OUR FIRST GEODATAFRAME
# ============================================================

import pandas as pd
import geopandas as gpd
from pathlib import Path

# ------------------------------------------------------------
# 1. PROJECT PATHS
# ------------------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = (
    PROJECT_DIR
    / "data"
    / "cleaned"
    / "minigrids_cleaned.csv"
)

# ------------------------------------------------------------
# 2. LOAD THE DATASET USING PANDAS
# ------------------------------------------------------------

df = pd.read_csv(DATA_FILE)

print("\n1. ORIGINAL PANDAS DATAFRAME")
print("-" * 50)

print(df[["community", "lat", "lon", "power_kw"]])

print("\nData type:", type(df))

# ------------------------------------------------------------
# 3. CONVERT COORDINATES INTO GEOGRAPHICAL POINTS
# ------------------------------------------------------------

geometry = gpd.points_from_xy(
    df["lon"],
    df["lat"]
)

# ------------------------------------------------------------
# 4. CREATE A GEODATAFRAME
# ------------------------------------------------------------

gdf = gpd.GeoDataFrame(
    df,
    geometry=geometry,
    crs="EPSG:4326"
)

print("\n2. NEW GEODATAFRAME")
print("-" * 50)

print(gdf[["community", "power_kw", "geometry"]])

print("\nData type:", type(gdf))

# ------------------------------------------------------------
# 5. INSPECT GEOGRAPHICAL INFORMATION
# ------------------------------------------------------------

print("\n3. GEOGRAPHICAL INFORMATION")
print("-" * 50)

print("Coordinate Reference System:")
print(gdf.crs)

print("\nGeometry types:")
print(gdf.geom_type.value_counts())

print("\nTotal geographical features:")
print(len(gdf))

print("\nGeographical boundaries:")
print(gdf.total_bounds)

# ------------------------------------------------------------
# 6. INSPECT INDIVIDUAL POINTS
# ------------------------------------------------------------

print("\n4. COMMUNITY COORDINATES")
print("-" * 50)

for _, row in gdf.iterrows():

    print(f"\nCommunity: {row['community']}")
    print(f"Longitude: {row.geometry.x}")
    print(f"Latitude: {row.geometry.y}")
    print(f"Power capacity: {row['power_kw']} kW")

# ------------------------------------------------------------
# 7. CHECK GEOMETRY VALIDITY
# ------------------------------------------------------------

print("\n5. GEOMETRY VALIDATION")
print("-" * 50)

print("Missing geometries:", gdf.geometry.isna().sum())
print("Empty geometries:", gdf.geometry.is_empty.sum())
print("Valid geometries:", gdf.geometry.is_valid.all())

print("\nFirst GeoPandas practical completed.")
print("=" * 50)
