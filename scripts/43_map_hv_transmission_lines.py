
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

FILE = PROJECT_DIR / "data" / "cleaned" / "hv_transmission_lines_cleaned.csv"
OUTPUT = PROJECT_DIR / "outputs" / "figures" / "hv_transmission_lines_map.png"

df = pd.read_csv(FILE)

geometry = gpd.GeoSeries.from_wkt(df["geom"])
gdf = gpd.GeoDataFrame(df, geometry=geometry)

fig, ax = plt.subplots(figsize=(11, 9))

gdf.plot(
    ax=ax,
    column="volt",
    categorical=True,
    legend=True,
    linewidth=1.5
)

ax.set_title(
    "HV Transmission Lines",
    fontsize=15,
    fontweight="bold",
    pad=18
)

ax.set_xlabel("Longitude (coordinate X)")
ax.set_ylabel("Latitude (coordinate Y)")
ax.grid(True, linestyle="--", alpha=0.4)

fig.subplots_adjust(bottom=0.13)

fig.text(
    0.5, 0.035,
    f"Source: Nigeria Electrification Atlas | Records mapped: {len(gdf)}",
    ha="center",
    va="center",
    fontsize=9
)

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

plt.savefig(OUTPUT, dpi=300, bbox_inches="tight")
plt.show()

print("HV transmission line map created successfully.")
print(f"Records mapped: {len(gdf)}")
print(f"Voltage categories: {gdf['volt'].nunique()}")
print(f"Saved to: {OUTPUT}")
