
# ============================================================
# NIGERIA ELECTRIFICATION ATLAS
# GEOPANDAS LESSON 2
# MAPPING MINI-GRID LOCATIONS
# ============================================================

import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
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

FIGURE_DIR = PROJECT_DIR / "outputs" / "figures"
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = FIGURE_DIR / "minigrid_locations_map.png"

# ------------------------------------------------------------
# 2. LOAD DATA
# ------------------------------------------------------------

df = pd.read_csv(DATA_FILE)

# ------------------------------------------------------------
# 3. CREATE GEODATAFRAME
# ------------------------------------------------------------

gdf = gpd.GeoDataFrame(
    df,
    geometry=gpd.points_from_xy(df["lon"], df["lat"]),
    crs="EPSG:4326"
)

# ------------------------------------------------------------
# 4. CREATE THE MAP
# ------------------------------------------------------------

fig, ax = plt.subplots(figsize=(11, 8))

# Marker sizes represent installed power capacity.
marker_sizes = gdf["power_kw"] * 12

gdf.plot(
    ax=ax,
    markersize=marker_sizes,
    color="#2878B5",
    edgecolor="black",
    linewidth=0.8,
    alpha=0.8
)

# ------------------------------------------------------------
# 5. ADD COMMUNITY LABELS
# ------------------------------------------------------------

for _, row in gdf.iterrows():

    ax.annotate(
        row["community"],
        xy=(row.geometry.x, row.geometry.y),
        xytext=(7, 7),
        textcoords="offset points",
        fontsize=9
    )

# ------------------------------------------------------------
# 6. ADD MAP DETAILS
# ------------------------------------------------------------

ax.set_title(
    "Mini-Grid Locations in Etche LGA, Rivers State",
    fontsize=15,
    fontweight="bold",
    pad=18
)

ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")

ax.grid(
    True,
    linestyle="--",
    alpha=0.4
)

# Keep geographical proportions approximately consistent.
ax.set_aspect("equal", adjustable="datalim")

# ------------------------------------------------------------
# 7. ADD CAPACITY LEGEND
# ------------------------------------------------------------

legend_values = [10, 30, 50]

for value in legend_values:
    ax.scatter(
        [],
        [],
        s=value * 12,
        color="#2878B5",
        edgecolor="black",
        alpha=0.8,
        label=f"{value} kW"
    )

ax.legend(
    title="Installed Capacity",
    loc="best",
    frameon=True
)

# ------------------------------------------------------------
# 8. ADD SOURCE NOTE
# ------------------------------------------------------------

fig.text(
    0.01,
    0.01,
    "Source: Nigeria Electrification Atlas mini-grid dataset. "
    "Four recorded locations.",
    fontsize=8,
    color="gray"
)

plt.tight_layout(rect=[0, 0.04, 1, 1])

# ------------------------------------------------------------
# 9. SAVE AND DISPLAY MAP
# ------------------------------------------------------------

plt.savefig(
    OUTPUT_FILE,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nMini-grid map created successfully.")
print(f"Saved to: {OUTPUT_FILE}")
print(f"Number of mapped locations: {len(gdf)}")
print(f"Total installed capacity: {gdf['power_kw'].sum()} kW")
