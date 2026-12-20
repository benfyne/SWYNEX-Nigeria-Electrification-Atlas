
from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


# ==========================================================
# 1. PROJECT PATHS
# ==========================================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    PROJECT_DIR
    / "outputs"
    / "unified_electricity_inventory.gpkg"
)

FIGURES_DIR = PROJECT_DIR / "outputs" / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

RIVERS_MAP = FIGURES_DIR / "advanced_rivers_infrastructure_map.png"
HV_MAP = FIGURES_DIR / "advanced_hv_transmission_map.png"


# ==========================================================
# 2. LOAD INTEGRATED DATA
# ==========================================================

print("=" * 70)
print("ADVANCED ELECTRICITY INFRASTRUCTURE MAPPING")
print("=" * 70)

print("\n1. Loading integrated GeoPackage...")

gdf = gpd.read_file(
    INPUT_FILE,
    layer="electricity_infrastructure"
)

print(f"Total records: {len(gdf):,}")
print(f"CRS: {gdf.crs}")

if gdf.crs is None:
    raise ValueError("Input GeoPackage has no CRS.")

# Separate infrastructure categories.
mv = gdf[
    gdf["asset_type"] == "MV Distribution Line"
].copy()

hv = gdf[
    gdf["asset_type"] == "HV Transmission Line"
].copy()

offgrid = gdf[
    gdf["asset_type"] == "Off-grid Settlement"
].copy()

minigrids = gdf[
    gdf["asset_type"] == "Mini-grid"
].copy()

print("\nDataset records:")
print(f"MV distribution lines: {len(mv):,}")
print(f"HV transmission lines: {len(hv):,}")
print(f"Off-grid settlements: {len(offgrid):,}")
print(f"Mini-grids: {len(minigrids):,}")


# ==========================================================
# 3. PROJECT RIVERS STATE DATA
# ==========================================================

print("\n2. Preparing Rivers infrastructure map...")

# UTM Zone 32N is suitable for this local Rivers analysis.
local_crs = "EPSG:32632"

mv_local = mv.to_crs(local_crs)
offgrid_local = offgrid.to_crs(local_crs)
minigrids_local = minigrids.to_crs(local_crs)


# ==========================================================
# 4. CREATE RIVERS STATE INFRASTRUCTURE MAP
# ==========================================================

print("\n3. Creating Rivers State infrastructure map...")

fig, ax = plt.subplots(figsize=(14, 11))

# MV distribution lines.
mv_local.plot(
    ax=ax,
    color="steelblue",
    linewidth=0.45,
    alpha=0.65,
    zorder=1,
)

# Off-grid settlement survey locations.
offgrid_local.plot(
    ax=ax,
    color="darkorange",
    markersize=28,
    marker="o",
    edgecolor="black",
    linewidth=0.4,
    alpha=0.9,
    zorder=3,
)

# Mini-grid locations.
minigrids_local.plot(
    ax=ax,
    color="darkgreen",
    markersize=110,
    marker="*",
    edgecolor="black",
    linewidth=0.7,
    zorder=4,
)

ax.set_title(
    "Rivers State Electricity Infrastructure",
    fontsize=17,
    fontweight="bold",
    pad=20,
)

ax.set_xlabel("Easting (metres)", fontsize=11)
ax.set_ylabel("Northing (metres)", fontsize=11)

ax.grid(
    True,
    linestyle="--",
    linewidth=0.5,
    alpha=0.4,
)

legend_items = [
    Line2D(
        [0], [0],
        color="steelblue",
        linewidth=2,
        label="MV Distribution Lines",
    ),
    Line2D(
        [0], [0],
        marker="o",
        color="darkorange",
        markeredgecolor="black",
        linestyle="None",
        markersize=7,
        label="Off-grid Settlements",
    ),
    Line2D(
        [0], [0],
        marker="*",
        color="darkgreen",
        markeredgecolor="black",
        linestyle="None",
        markersize=13,
        label="Mini-grids",
    ),
]

ax.legend(
    handles=legend_items,
    loc="best",
    frameon=True,
    fontsize=10,
)

fig.text(
    0.5,
    0.025,
    "Source: Nigeria Electrification Atlas datasets. "
    "Spatial locations do not establish electrical connectivity.",
    ha="center",
    fontsize=9,
)

fig.tight_layout(rect=[0, 0.05, 1, 1])

fig.savefig(
    RIVERS_MAP,
    dpi=300,
    bbox_inches="tight",
)

plt.close(fig)

print(f"Rivers map saved: {RIVERS_MAP}")


# ==========================================================
# 5. CREATE HV TRANSMISSION MAP
# ==========================================================

print("\n4. Creating HV transmission network map...")

# Keep the geographic CRS for the wider network overview.
# This map is for visual overview, not distance measurement.

fig, ax = plt.subplots(figsize=(13, 9))

hv_132 = hv[
    hv["voltage_kv"] == 132
]

hv_330 = hv[
    hv["voltage_kv"] == 330
]

hv_other = hv[
    ~hv["voltage_kv"].isin([132, 330])
]

if not hv_132.empty:
    hv_132.plot(
        ax=ax,
        color="royalblue",
        linewidth=1.8,
        alpha=0.85,
    )

if not hv_330.empty:
    hv_330.plot(
        ax=ax,
        color="firebrick",
        linewidth=1.8,
        alpha=0.85,
    )

if not hv_other.empty:
    hv_other.plot(
        ax=ax,
        color="grey",
        linewidth=1.8,
        alpha=0.85,
    )

ax.set_title(
    "High-Voltage Transmission Network",
    fontsize=17,
    fontweight="bold",
    pad=20,
)

ax.set_xlabel("Longitude (degrees)", fontsize=11)
ax.set_ylabel("Latitude (degrees)", fontsize=11)

ax.grid(
    True,
    linestyle="--",
    linewidth=0.5,
    alpha=0.4,
)

hv_legend = [
    Line2D(
        [0], [0],
        color="royalblue",
        linewidth=2,
        label="132 kV",
    ),
    Line2D(
        [0], [0],
        color="firebrick",
        linewidth=2,
        label="330 kV",
    ),
]

if not hv_other.empty:
    hv_legend.append(
        Line2D(
            [0], [0],
            color="grey",
            linewidth=2,
            label="Other / Unclassified",
        )
    )

ax.legend(
    handles=hv_legend,
    loc="best",
    fontsize=10,
)

fig.text(
    0.5,
    0.025,
    "Source: Nigeria Electrification Atlas. "
    "The mapped transmission routes extend beyond Rivers State.",
    ha="center",
    fontsize=9,
)

fig.tight_layout(rect=[0, 0.05, 1, 1])

fig.savefig(
    HV_MAP,
    dpi=300,
    bbox_inches="tight",
)

plt.close(fig)


# ==========================================================
# 6. FINAL SUMMARY
# ==========================================================

print(f"HV transmission map saved: {HV_MAP}")

print("\n" + "=" * 70)
print("ADVANCED MAPPING COMPLETED")
print("=" * 70)

print(f"\nRivers infrastructure map: {RIVERS_MAP}")
print(f"HV transmission map: {HV_MAP}")

print("\nMaps generated successfully.")
