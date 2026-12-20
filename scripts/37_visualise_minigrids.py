
# ============================================================
# NIGERIA ELECTRIFICATION ATLAS
# MINI-GRID DATASET: VISUALISATION
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ------------------------------------------------------------
# 1. PROJECT PATHS
# ------------------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = PROJECT_DIR / "data" / "cleaned" / "minigrids_cleaned.csv"

FIGURE_DIR = PROJECT_DIR / "outputs" / "figures"
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = FIGURE_DIR / "minigrids_summary.png"

# ------------------------------------------------------------
# 2. LOAD DATA
# ------------------------------------------------------------

df = pd.read_csv(DATA_FILE)

print("\nMINI-GRID VISUALISATION")
print("=" * 50)

# ------------------------------------------------------------
# 3. VISUAL STYLE
# ------------------------------------------------------------

sns.set_theme(style="whitegrid", context="notebook")

fig, axes = plt.subplots(
    nrows=1,
    ncols=3,
    figsize=(16, 5)
)

fig.suptitle(
    "Rivers State Mini-Grid Infrastructure Summary",
    fontsize=16,
    fontweight="bold",
    y=1.04
)

# ------------------------------------------------------------
# 4. CHART 1: INSTALLED CAPACITY BY COMMUNITY
# ------------------------------------------------------------

capacity_df = df[
    ["community", "power_kw"]
].sort_values(
    by="power_kw",
    ascending=True
)

sns.barplot(
    data=capacity_df,
    x="power_kw",
    y="community",
    ax=axes[0],
    color="#2878B5"
)

axes[0].set_title(
    "Installed Power Capacity",
    fontweight="bold"
)

axes[0].set_xlabel("Capacity (kW)")
axes[0].set_ylabel("Community")

for container in axes[0].containers:
    axes[0].bar_label(
        container,
        fmt="%.0f kW",
        padding=4
    )

# ------------------------------------------------------------
# 5. CHART 2: LOCATION CONFIRMATION
# ------------------------------------------------------------

location_counts = (
    df["located"]
    .value_counts()
    .reindex(["Yes", "Maybe"], fill_value=0)
    .reset_index()
)

location_counts.columns = ["Location Status", "Count"]

sns.barplot(
    data=location_counts,
    x="Count",
    y="Location Status",
    ax=axes[1],
    color="#E69F00"
)

axes[1].set_title(
    "Location Confirmation",
    fontweight="bold"
)

axes[1].set_xlabel("Number of Records")
axes[1].set_ylabel("Recorded Status")

for container in axes[1].containers:
    axes[1].bar_label(
        container,
        fmt="%d",
        padding=4
    )

axes[1].set_xlim(0, 4.5)

# ------------------------------------------------------------
# 6. CHART 3: CONNECTION DATA AVAILABILITY
# ------------------------------------------------------------

connection_counts = pd.Series({
    "Recorded": df["number_of_connections"].notna().sum(),
    "Missing": df["number_of_connections"].isna().sum()
})

connection_df = connection_counts.reset_index()
connection_df.columns = ["Data Status", "Count"]

sns.barplot(
    data=connection_df,
    x="Count",
    y="Data Status",
    ax=axes[2],
    color="#3A9D76"
)

axes[2].set_title(
    "Connection Data Availability",
    fontweight="bold"
)

axes[2].set_xlabel("Number of Records")
axes[2].set_ylabel("Data Status")

for container in axes[2].containers:
    axes[2].bar_label(
        container,
        fmt="%d",
        padding=4
    )

axes[2].set_xlim(0, 4.5)

# ------------------------------------------------------------
# 7. FINAL LAYOUT
# ------------------------------------------------------------

for ax in axes:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

plt.tight_layout()

# ------------------------------------------------------------
# 8. SAVE FIGURE
# ------------------------------------------------------------

plt.savefig(
    OUTPUT_FILE,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nVisualisation completed successfully.")
print(f"Chart saved to: {OUTPUT_FILE}")

print("\nOutput file exists:", OUTPUT_FILE.exists())
print("=" * 50)
