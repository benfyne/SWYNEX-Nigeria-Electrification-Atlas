
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

MV_FILE = PROJECT_DIR / "data" / "cleaned" / "mv_distribution_lines_cleaned.csv"
MINIGRID_FILE = PROJECT_DIR / "data" / "cleaned" / "minigrids_cleaned.csv"

OUTPUT = PROJECT_DIR / "outputs" / "figures" / "minigrids_with_mv_lines.png"

# Load MV distribution lines
mv_df = pd.read_csv(MV_FILE)
mv_geometry = gpd.GeoSeries.from_wkt(mv_df["geom"])
mv_gdf = gpd.GeoDataFrame(mv_df, geometry=mv_geometry)

# Load mini-grid locations
mini_df = pd.read_csv(MINIGRID_FILE)

mini_gdf = gpd.GeoDataFrame(
    mini_df,
    geometry=gpd.points_from_xy(mini_df["lon"], mini_df["lat"])
)

# Create the map
fig, ax = plt.subplots(figsize=(12, 10))

# Plot MV distribution lines
mv_gdf.plot(
    ax=ax,
    color="steelblue",
    linewidth=0.5,
    label="MV distribution lines"
)

# Plot mini-grid locations
mini_gdf.plot(
    ax=ax,
    color="red",
    markersize=mini_gdf["power_kw"] * 12,
    edgecolor="black",
    linewidth=0.8,
    label="Mini-grid locations"
)

# Add community labels
for _, row in mini_gdf.iterrows():
    ax.annotate(
        row["community"],
        xy=(row["lon"], row["lat"]),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=8
    )

ax.set_title(
    "Mini-grid Locations and MV Distribution Lines",
    fontsize=14,
    fontweight="bold",
    pad=18
)

ax.set_xlabel("Longitude (coordinate X)")
ax.set_ylabel("Latitude (coordinate Y)")

ax.grid(True, linestyle="--", alpha=0.4)
ax.legend(loc="best")

fig.subplots_adjust(bottom=0.13)

fig.text(
    0.5, 0.035,
    "Source: Nigeria Electrification Atlas | Exploratory spatial overlay",
    ha="center",
    fontsize=9
)

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

plt.savefig(OUTPUT, dpi=300, bbox_inches="tight")
plt.show()

print("Spatial overlay created successfully.")
print(f"MV line records: {len(mv_gdf)}")
print(f"Mini-grid locations: {len(mini_gdf)}")
print(f"Total mini-grid capacity: {mini_gdf['power_kw'].sum()} kW")
print(f"Saved to: {OUTPUT}")
