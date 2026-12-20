
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt

from pathlib import Path

# ============================================================
# NIGERIA ELECTRIFICATION ATLAS
# SPATIAL INTERSECTION AND CLIPPING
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

print("=" * 65)
print("SPATIAL INTERSECTION AND CLIPPING")
print("=" * 65)

minigrid_df = pd.read_csv(MINIGRID_FILE)
mv_df = pd.read_csv(MV_FILE)

print("\n1. DATA LOADED")
print("Mini-grid records:", len(minigrid_df))
print("MV line records:", len(mv_df))


# 3. CREATE GEODATAFRAMES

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

print("\n2. GEODATAFRAMES CREATED")
print("Mini-grid CRS:", minigrids.crs)
print("MV line CRS:", mv_lines.crs)


# 4. TRANSFORM TO PROJECTED CRS

PROJECTED_CRS = "EPSG:32632"

minigrids_projected = minigrids.to_crs(PROJECTED_CRS)
mv_projected = mv_lines.to_crs(PROJECTED_CRS)

print("\n3. CRS TRANSFORMATION")
print("Projected CRS:", PROJECTED_CRS)


# 5. CREATE 500-METRE BUFFERS

BUFFER_DISTANCE = 500

buffers = minigrids_projected[
    ["community", "geometry"]
].copy()

buffers["geometry"] = (
    buffers.geometry.buffer(BUFFER_DISTANCE)
)

print("\n4. BUFFERS CREATED")
print("Number of buffers:", len(buffers))
print("Buffer distance:", BUFFER_DISTANCE, "metres")


# 6. PREPARE MV LINE DATA

# Remove the original WKT text column.
# We will use the actual GeoPandas geometry column.

mv_for_clipping = mv_projected.drop(
    columns=["geom"],
    errors="ignore"
).copy()

print("\n5. MV DATA PREPARED")
print("Available MV attributes:")
print(mv_for_clipping.columns.tolist())


# 7. PERFORM SPATIAL INTERSECTION

# Extract only the portions of MV lines
# that fall inside the mini-grid buffers.

clipped_lines = gpd.overlay(
    mv_for_clipping,
    buffers,
    how="intersection",
    keep_geom_type=True
)

print("\n6. SPATIAL CLIPPING COMPLETED")
print("Clipped line segments:", len(clipped_lines))


# 8. CALCULATE CLIPPED LINE LENGTHS

# Geometry lengths are measured in metres
# because the data uses EPSG:32632.

clipped_lines["clipped_length_metres"] = (
    clipped_lines.geometry.length
)

clipped_lines["clipped_length_km"] = (
    clipped_lines["clipped_length_metres"] / 1000
)

clipped_lines["clipped_length_km"] = (
    clipped_lines["clipped_length_km"].round(4)
)

print("\n7. CLIPPED LINE LENGTHS")
print(
    clipped_lines[
        [
            "community",
            "clipped_length_metres",
            "clipped_length_km"
        ]
    ].to_string(index=False)
)


# 9. SUMMARISE BY COMMUNITY

if not clipped_lines.empty:

    summary = (
        clipped_lines.groupby("community")
        .agg(
            clipped_mv_segments=("community", "size"),
            total_clipped_length_km=(
                "clipped_length_km",
                "sum"
            )
        )
        .reset_index()
    )

else:

    summary = pd.DataFrame(
        columns=[
            "community",
            "clipped_mv_segments",
            "total_clipped_length_km"
        ]
    )

results = minigrid_df[
    ["community", "lga_name", "power_kw"]
].merge(
    summary,
    on="community",
    how="left"
)

results["clipped_mv_segments"] = (
    results["clipped_mv_segments"]
    .fillna(0)
    .astype(int)
)

results["total_clipped_length_km"] = (
    results["total_clipped_length_km"]
    .fillna(0)
    .round(4)
)

print("\n8. COMMUNITY SUMMARY")
print(results.to_string(index=False))


# 10. SAVE SPATIAL DATASET AS GEOJSON

geojson_file = (
    CLEANED_DIR / "mv_lines_clipped_to_minigrid_buffers.geojson"
)

clipped_lines.to_file(
    geojson_file,
    driver="GeoJSON"
)

print("\n9. GEOJSON SAVED")
print(geojson_file)


# 11. SAVE ATTRIBUTE DATA AS CSV

csv_file = (
    CLEANED_DIR / "mv_lines_clipped_to_minigrid_buffers.csv"
)

clipped_csv = clipped_lines.copy()

clipped_csv["geometry_wkt"] = (
    clipped_csv.geometry.to_wkt()
)

clipped_csv = pd.DataFrame(
    clipped_csv.drop(columns="geometry")
)

clipped_csv.to_csv(
    csv_file,
    index=False
)

print("\n10. CSV SAVED")
print(csv_file)


# 12. SAVE COMMUNITY SUMMARY

summary_file = (
    CLEANED_DIR / "minigrid_clipped_mv_summary.csv"
)

results.to_csv(
    summary_file,
    index=False
)

print("\n11. SUMMARY SAVED")
print(summary_file)


# 13. CREATE MAP

fig, ax = plt.subplots(figsize=(12, 10))

mv_projected.plot(
    ax=ax,
    color="lightgrey",
    linewidth=0.5,
    alpha=0.5,
    label="All MV distribution lines"
)

buffers.boundary.plot(
    ax=ax,
    color="orange",
    linewidth=1.4,
    label="500-metre buffers"
)

if not clipped_lines.empty:

    clipped_lines.plot(
        ax=ax,
        color="blue",
        linewidth=2,
        label="Clipped MV line segments"
    )

minigrids_projected.plot(
    ax=ax,
    color="red",
    markersize=55,
    edgecolor="black",
    label="Mini-grid locations"
)

for _, row in minigrids_projected.iterrows():

    ax.annotate(
        row["community"],
        xy=(row.geometry.x, row.geometry.y),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=8
    )

ax.set_title(
    "MV Distribution Lines Clipped to Mini-grid Buffers",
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
    "Clipped geometry represents spatial overlap, "
    "not confirmed electrical connectivity.",
    ha="center",
    fontsize=8
)

fig.subplots_adjust(bottom=0.12)

map_file = (
    OUTPUT_DIR / "mv_lines_clipped_to_minigrid_buffers.png"
)

plt.savefig(
    map_file,
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# 14. FINAL SUMMARY

print("\n" + "=" * 65)
print("FINAL SUMMARY")
print("=" * 65)

print("Original MV records:", len(mv_projected))
print("Mini-grid buffers:", len(buffers))
print("Clipped MV segments:", len(clipped_lines))

print(
    "Total clipped line length (km):",
    round(clipped_lines.geometry.length.sum() / 1000, 4)
)

print("\nGenerated files:")
print(geojson_file)
print(csv_file)
print(summary_file)
print(map_file)

print("\nAnalysis completed successfully.")
