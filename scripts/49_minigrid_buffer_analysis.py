
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt

from pathlib import Path

# ============================================================
# NIGERIA ELECTRIFICATION ATLAS
# MINIGRID 500-METRE BUFFER ANALYSIS
# ============================================================

# 1. PROJECT PATHS

BASE_DIR = Path(__file__).resolve().parent.parent

MINIGRID_FILE = (
    BASE_DIR / "data" / "cleaned" / "minigrids_cleaned.csv"
)

MV_FILE = (
    BASE_DIR / "data" / "cleaned" / "mv_distribution_lines_cleaned.csv"
)

CLEANED_DIR = BASE_DIR / "data" / "cleaned"
OUTPUT_DIR = BASE_DIR / "outputs" / "figures"

CLEANED_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# 2. LOAD DATA

print("=" * 60)
print("MINIGRID BUFFER ANALYSIS")
print("=" * 60)

minigrid_df = pd.read_csv(MINIGRID_FILE)
mv_df = pd.read_csv(MV_FILE)

print("\n1. DATA LOADED")
print("Mini-grid records:", len(minigrid_df))
print("MV distribution line records:", len(mv_df))


# 3. CHECK REQUIRED COLUMNS

required_minigrid_columns = [
    "community",
    "lga_name",
    "power_kw",
    "lat",
    "lon"
]

required_mv_columns = [
    "FID",
    "geom"
]

for column in required_minigrid_columns:
    if column not in minigrid_df.columns:
        raise ValueError(
            f"Missing mini-grid column: {column}"
        )

for column in required_mv_columns:
    if column not in mv_df.columns:
        raise ValueError(
            f"Missing MV column: {column}"
        )

print("\n2. REQUIRED COLUMNS VERIFIED")


# 4. CREATE GEODATAFRAMES

minigrids = gpd.GeoDataFrame(
    minigrid_df,
    geometry=gpd.points_from_xy(
        minigrid_df["lon"],
        minigrid_df["lat"]
    ),
    crs="EPSG:4326"
)

mv_lines = gpd.GeoDataFrame(
    mv_df,
    geometry=gpd.GeoSeries.from_wkt(
        mv_df["geom"],
        crs="EPSG:4326"
    )
)

print("\n3. GEODATAFRAMES CREATED")
print("Mini-grid CRS:", minigrids.crs)
print("MV line CRS:", mv_lines.crs)


# 5. TRANSFORM TO PROJECTED CRS

PROJECTED_CRS = "EPSG:32632"

minigrids_projected = minigrids.to_crs(PROJECTED_CRS)
mv_projected = mv_lines.to_crs(PROJECTED_CRS)

print("\n4. PROJECTED CRS")
print("Mini-grids:", minigrids_projected.crs)
print("MV lines:", mv_projected.crs)


# 6. CREATE 500-METRE BUFFERS

BUFFER_DISTANCE = 500

minigrid_buffers = minigrids_projected.copy()

minigrid_buffers["geometry"] = (
    minigrid_buffers.geometry.buffer(
        BUFFER_DISTANCE
    )
)

print("\n5. BUFFER ANALYSIS")
print("Buffer distance:", BUFFER_DISTANCE, "metres")
print("Number of buffers:", len(minigrid_buffers))


# 7. ANALYSE MV LINES WITHIN EACH BUFFER

analysis_results = []

for index, buffer_row in minigrid_buffers.iterrows():

    community = buffer_row["community"]
    buffer_geometry = buffer_row.geometry

    # Identify MV line geometries intersecting this buffer.

    intersects_buffer = (
        mv_projected.geometry.intersects(buffer_geometry)
    )

    nearby_lines = mv_projected.loc[
        intersects_buffer
    ].copy()

    # Calculate the actual portion of each line
    # located inside the buffer.

    clipped_geometries = (
        nearby_lines.geometry.intersection(
            buffer_geometry
        )
    )

    # Count distinct MV records.

    nearby_line_count = nearby_lines["FID"].nunique()

    # Calculate the combined length of the clipped
    # line portions, converting metres to kilometres.

    total_length_metres = clipped_geometries.length.sum()

    total_length_km = total_length_metres / 1000

    analysis_results.append({
        "community": community,
        "nearby_mv_line_records": nearby_line_count,
        "mv_line_length_within_buffer_km": round(
            total_length_km, 4
        ),
        "mv_line_within_500m": nearby_line_count > 0
    })


# 8. CREATE RESULTS TABLE

summary = pd.DataFrame(analysis_results)

results = minigrid_df[
    ["community", "lga_name", "power_kw"]
].merge(
    summary,
    on="community",
    how="left"
)

print("\n6. BUFFER ANALYSIS RESULTS")
print(results.to_string(index=False))


# 9. SAVE RESULTS

results_file = (
    CLEANED_DIR / "minigrid_500m_buffer_analysis.csv"
)

results.to_csv(
    results_file,
    index=False
)

print("\nResults saved to:")
print(results_file)


# 10. CREATE MAP

fig, ax = plt.subplots(figsize=(12, 10))

# MV distribution lines

mv_projected.plot(
    ax=ax,
    color="grey",
    linewidth=0.6,
    alpha=0.6,
    label="MV distribution lines"
)

# Buffer boundaries

minigrid_buffers.boundary.plot(
    ax=ax,
    color="orange",
    linewidth=1.5,
    label="500-metre buffers"
)

# Mini-grid locations

minigrids_projected.plot(
    ax=ax,
    color="red",
    markersize=55,
    edgecolor="black",
    label="Mini-grid locations"
)

# Community labels

for _, row in minigrids_projected.iterrows():

    ax.annotate(
        row["community"],
        xy=(row.geometry.x, row.geometry.y),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=8
    )

ax.set_title(
    "Mini-grid Locations and 500-metre MV Line Buffers",
    fontsize=14,
    fontweight="bold",
    pad=20
)

ax.set_xlabel("Easting (metres)")
ax.set_ylabel("Northing (metres)")

ax.legend(loc="best")
ax.grid(alpha=0.2)

fig.text(
    0.5,
    0.025,
    "Source: Nigeria Electrification Atlas. "
    "Buffer analysis measures spatial proximity, "
    "not electrical connectivity.",
    ha="center",
    fontsize=8
)

fig.subplots_adjust(bottom=0.12)

map_file = (
    OUTPUT_DIR / "minigrid_500m_buffer_analysis.png"
)

plt.savefig(
    map_file,
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# 11. FINAL SUMMARY

print("\n" + "=" * 60)
print("FINAL SUMMARY")
print("=" * 60)

print("Mini-grid locations:", len(minigrids_projected))
print("MV distribution line records:", len(mv_projected))
print("Buffer distance:", BUFFER_DISTANCE, "metres")

print(
    "Mini-grids with MV lines within 500 metres:",
    int(results["mv_line_within_500m"].sum())
)

print(
    "Mini-grids without MV lines within 500 metres:",
    int((~results["mv_line_within_500m"]).sum())
)

print("\nResults saved to:")
print(results_file)

print("\nMap saved to:")
print(map_file)

print("\nAnalysis completed successfully.")
