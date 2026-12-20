
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Input files
MV_FILE = PROJECT_DIR / "data" / "cleaned" / "mv_distribution_lines_cleaned.csv"
HV_FILE = PROJECT_DIR / "data" / "cleaned" / "hv_transmission_lines_cleaned.csv"
MINI_FILE = PROJECT_DIR / "data" / "cleaned" / "minigrids_cleaned.csv"

# Output files
OUTPUT_DIR = PROJECT_DIR / "data" / "cleaned"
FIGURE_DIR = PROJECT_DIR / "outputs" / "figures"

OUTPUT_CSV = OUTPUT_DIR / "minigrid_nearest_mv_distances.csv"
OUTPUT_MAP = FIGURE_DIR / "minigrids_distance_to_mv_map.png"

# Coordinate reference systems
SOURCE_CRS = "EPSG:4326"
PROJECTED_CRS = "EPSG:32632"

print("=" * 60)
print("CRS TRANSFORMATION AND DISTANCE ANALYSIS")
print("=" * 60)

# --------------------------------------------------
# 1. LOAD THE DATASETS
# --------------------------------------------------

mv_df = pd.read_csv(MV_FILE)
hv_df = pd.read_csv(HV_FILE)
mini_df = pd.read_csv(MINI_FILE)

# --------------------------------------------------
# 2. CREATE GEODATAFRAMES
# --------------------------------------------------

mv_gdf = gpd.GeoDataFrame(
    mv_df,
    geometry=gpd.GeoSeries.from_wkt(mv_df["geom"]),
    crs=SOURCE_CRS
)

hv_gdf = gpd.GeoDataFrame(
    hv_df,
    geometry=gpd.GeoSeries.from_wkt(hv_df["geom"]),
    crs=SOURCE_CRS
)

mini_gdf = gpd.GeoDataFrame(
    mini_df,
    geometry=gpd.points_from_xy(
        mini_df["lon"],
        mini_df["lat"]
    ),
    crs=SOURCE_CRS
)

print("\n1. ORIGINAL CRS")
print("MV:", mv_gdf.crs)
print("HV:", hv_gdf.crs)
print("Mini-grids:", mini_gdf.crs)

# --------------------------------------------------
# 3. TRANSFORM TO UTM ZONE 32N
# --------------------------------------------------

mv_projected = mv_gdf.to_crs(PROJECTED_CRS)
hv_projected = hv_gdf.to_crs(PROJECTED_CRS)
mini_projected = mini_gdf.to_crs(PROJECTED_CRS)

print("\n2. TRANSFORMED CRS")
print("MV:", mv_projected.crs)
print("HV:", hv_projected.crs)
print("Mini-grids:", mini_projected.crs)

# --------------------------------------------------
# 4. CHECK PROJECTED COORDINATES
# --------------------------------------------------

print("\n3. PROJECTED COORDINATE BOUNDS")

print("MV bounds:")
print(mv_projected.total_bounds)

print("\nHV bounds:")
print(hv_projected.total_bounds)

print("\nMini-grid bounds:")
print(mini_projected.total_bounds)

# --------------------------------------------------
# 5. FIND THE NEAREST MV LINE TO EACH MINI-GRID
# --------------------------------------------------

nearest = gpd.sjoin_nearest(
    mini_projected,
    mv_projected[["geometry"]],
    how="left",
    distance_col="distance_metres"
)

# Convert distance to kilometres
nearest["distance_km"] = (
    nearest["distance_metres"] / 1000
)

# Keep useful output columns
results = nearest[
    [
        "community",
        "lga_name",
        "power_kw",
        "distance_metres",
        "distance_km"
    ]
].copy()

results = results.sort_values("distance_metres")

print("\n4. DISTANCE TO NEAREST MV DISTRIBUTION LINE")
print(results.to_string(index=False))

# --------------------------------------------------
# 6. EXPORT DISTANCE RESULTS
# --------------------------------------------------

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

results.to_csv(OUTPUT_CSV, index=False)

print("\nDistance results saved to:")
print(OUTPUT_CSV)

# --------------------------------------------------
# 7. CREATE A SPATIAL MAP
# --------------------------------------------------

fig, ax = plt.subplots(figsize=(12, 10))

mv_projected.plot(
    ax=ax,
    color="steelblue",
    linewidth=0.6,
    label="MV distribution lines"
)

mini_projected.plot(
    ax=ax,
    color="red",
    markersize=mini_projected["power_kw"] * 12,
    edgecolor="black",
    linewidth=0.8,
    label="Mini-grid locations"
)

for _, row in mini_projected.iterrows():
    ax.annotate(
        row["community"],
        xy=(row.geometry.x, row.geometry.y),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=8
    )

ax.set_title(
    "Mini-grid Locations and MV Distribution Network",
    fontsize=14,
    fontweight="bold",
    pad=18
)

ax.set_xlabel("Easting (metres)")
ax.set_ylabel("Northing (metres)")

ax.grid(True, linestyle="--", alpha=0.4)
ax.legend()

fig.subplots_adjust(bottom=0.13)

fig.text(
    0.5,
    0.035,
    "Source: Nigeria Electrification Atlas | CRS: EPSG:32632",
    ha="center",
    fontsize=9
)

plt.savefig(OUTPUT_MAP, dpi=300, bbox_inches="tight")
plt.show()

# --------------------------------------------------
# 8. FINAL SUMMARY
# --------------------------------------------------

print("\n5. FINAL SUMMARY")
print("MV records:", len(mv_projected))
print("HV records:", len(hv_projected))
print("Mini-grid locations:", len(mini_projected))
print("Projected CRS:", PROJECTED_CRS)

print("\nMap saved to:")
print(OUTPUT_MAP)

print("\nAnalysis completed successfully.")

