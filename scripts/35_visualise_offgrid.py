
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================================
# NIGERIA ELECTRIFICATION ATLAS
# OFF-GRID SETTLEMENT SURVEY: DATA VISUALISATION
# ==========================================================

print("\nOFF-GRID SETTLEMENT SURVEY VISUALISATIONS")
print("=" * 60)


# ==========================================================
# 1. PROJECT PATHS AND DATA LOADING
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    BASE_DIR
    / "data"
    / "cleaned"
    / "offgrid_settlement_survey_cleaned.csv"
)

OUTPUT_DIR = BASE_DIR / "outputs" / "figures"

# Create output directory if it does not exist
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATA_PATH)

print("\nDATASET INFORMATION")
print("-" * 40)

print(f"Total settlements: {len(df)}")
print(f"Total columns: {len(df.columns)}")
print(f"Output directory: {OUTPUT_DIR}")


# ==========================================================
# 2. VISUALISATION SETTINGS
# ==========================================================

sns.set_theme(style="whitegrid")

plt.rcParams["figure.dpi"] = 120
plt.rcParams["savefig.dpi"] = 300
plt.rcParams["axes.titlesize"] = 14
plt.rcParams["axes.labelsize"] = 11
plt.rcParams["xtick.labelsize"] = 10
plt.rcParams["ytick.labelsize"] = 10

MAIN_BLUE = "steelblue"
DARK_BLUE = "navy"
LIGHT_BLUE = "skyblue"


# ==========================================================
# CHART 1: SETTLEMENTS BY LGA
# ==========================================================

print("\n1. Creating settlements by LGA chart...")

lga_counts = (
    df["lga_name"]
    .value_counts()
    .sort_values()
)

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    x=lga_counts.values,
    y=lga_counts.index,
    color=MAIN_BLUE
)

# Add record counts to bars
for container in ax.containers:
    ax.bar_label(container, padding=5, fontsize=10)

plt.title(
    "Number of Surveyed Settlements by LGA",
    pad=15
)

plt.xlabel("Number of Settlements")
plt.ylabel("Local Government Area")

plt.xlim(0, lga_counts.max() + 3)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "offgrid_settlements_by_lga.png",
    bbox_inches="tight"
)

plt.show()
plt.close()

print("Saved: offgrid_settlements_by_lga.png")


# ==========================================================
# CHART 2: GRID PRESENCE
# ==========================================================

print("\n2. Creating grid presence chart...")

grid_labels = {
    "yes_connected_national_grid": "Connected to national grid",
    "yes_not_connected_national_grid": "Grid present, not connected",
    "no": "No grid"
}

grid_counts = df["grid_presence"].value_counts()

grid_counts.index = grid_counts.index.map(
    lambda value: grid_labels.get(value, value)
)

grid_counts = grid_counts.sort_values()

plt.figure(figsize=(11, 6))

ax = sns.barplot(
    x=grid_counts.values,
    y=grid_counts.index,
    color=MAIN_BLUE
)

for container in ax.containers:
    ax.bar_label(container, padding=5, fontsize=10)

plt.title(
    "National Grid Presence Across Surveyed Settlements",
    pad=15
)

plt.xlabel("Number of Settlements")
plt.ylabel("Grid Presence")

plt.xlim(0, grid_counts.max() + 3)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "offgrid_grid_presence.png",
    bbox_inches="tight"
)

plt.show()
plt.close()

print("Saved: offgrid_grid_presence.png")


# ==========================================================
# CHART 3: GRID FUNCTIONALITY
# ==========================================================

print("\n3. Creating grid functionality chart...")

functionality = df["grid_functionality"].fillna("Missing")

function_counts = functionality.value_counts()

function_labels = {
    "everything_functional": "Everything functional",
    "never_functional": "Never functional",
    "Missing": "No response"
}

function_counts.index = function_counts.index.map(
    lambda value: function_labels.get(value, value)
)

function_counts = function_counts.sort_values()

plt.figure(figsize=(10, 6))

ax = sns.barplot(
    x=function_counts.values,
    y=function_counts.index,
    color=MAIN_BLUE
)

for container in ax.containers:
    ax.bar_label(container, padding=5, fontsize=10)

plt.title(
    "Reported Grid Functionality Across Settlements",
    pad=15
)

plt.xlabel("Number of Settlements")
plt.ylabel("Grid Functionality")

plt.xlim(0, function_counts.max() + 3)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "offgrid_grid_functionality.png",
    bbox_inches="tight"
)

plt.show()
plt.close()

print("Saved: offgrid_grid_functionality.png")


# ==========================================================
# CHART 4: HOUSEHOLD VS BUSINESS GENERATOR USAGE
# ==========================================================

print("\n4. Creating generator usage comparison chart...")

generator_order = [
    "10%",
    "25%",
    "50%",
    "75%",
    ">90%"
]

household_counts = (
    df["households_with_genset_percentage"]
    .value_counts()
    .reindex(generator_order, fill_value=0)
)

business_counts = (
    df["businesses_with_genset_percentage"]
    .value_counts()
    .reindex(generator_order, fill_value=0)
)

generator_data = pd.DataFrame({
    "Category": generator_order,
    "Households": household_counts.values,
    "Businesses": business_counts.values
})

generator_plot = generator_data.melt(
    id_vars="Category",
    var_name="Group",
    value_name="Settlements"
)

plt.figure(figsize=(11, 7))

ax = sns.barplot(
    data=generator_plot,
    x="Category",
    y="Settlements",
    hue="Group",
    order=generator_order,
    palette={
        "Households": MAIN_BLUE,
        "Businesses": LIGHT_BLUE
    }
)

for container in ax.containers:
    ax.bar_label(container, padding=3, fontsize=9)

plt.title(
    "Reported Generator Usage: Households vs Businesses",
    pad=15
)

plt.xlabel("Reported Generator Usage Category")
plt.ylabel("Number of Settlements")

plt.legend(
    title="Group",
    loc="upper right"
)

plt.ylim(0, 13)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "offgrid_generator_usage.png",
    bbox_inches="tight"
)

plt.show()
plt.close()

print("Saved: offgrid_generator_usage.png")


# ==========================================================
# CHART 5: GRID PRESENCE BY LGA
# ==========================================================

print("\n5. Creating grid presence by LGA chart...")

grid_by_lga = pd.crosstab(
    df["lga_name"],
    df["grid_presence"]
)

grid_by_lga = grid_by_lga.rename(
    columns=grid_labels
)

grid_by_lga = grid_by_lga.reindex(
    columns=[
        "No grid",
        "Grid present, not connected",
        "Connected to national grid"
    ],
    fill_value=0
)

ax = grid_by_lga.plot(
    kind="bar",
    stacked=True,
    figsize=(12, 7),
    color=[
        "lightcoral",
        "skyblue",
        "steelblue"
    ],
    width=0.7
)

# Add counts to each segment where the segment is non-zero
for container in ax.containers:
    labels = [
        f"{int(bar.get_width())}" if bar.get_width() > 0 else ""
        for bar in container
    ]

    ax.bar_label(
        container,
        labels=labels,
        label_type="center",
        fontsize=9
    )

plt.title(
    "National Grid Presence by Local Government Area",
    pad=15
)

plt.xlabel("Local Government Area")
plt.ylabel("Number of Settlements")

plt.legend(
    title="Grid Presence",
    loc="upper right"
)

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "offgrid_grid_presence_by_lga.png",
    bbox_inches="tight"
)

plt.show()
plt.close()

print("Saved: offgrid_grid_presence_by_lga.png")


# ==========================================================
# CHART 6: FUEL PRICE DISTRIBUTIONS
# ==========================================================

print("\n6. Creating fuel price distribution chart...")

fuel_columns = {
    "petrol_price_ngn_per_litre": "Petrol",
    "diesel_price_ngn_per_litre": "Diesel",
    "kerosene_price_ngn_per_litre": "Kerosene"
}

fuel_data = []

# Build a long-format dataset for plotting
for column, fuel_name in fuel_columns.items():

    for value in df[column].dropna():

        fuel_data.append({
            "Fuel": fuel_name,
            "Price (NGN/Litre)": value
        })

fuel_df = pd.DataFrame(fuel_data)

# Explicit order
fuel_order = [
    "Petrol",
    "Diesel",
    "Kerosene"
]

# Expected non-missing observations from the dataset
expected_sample_sizes = {
    "Petrol": 23,
    "Diesel": 7,
    "Kerosene": 16
}

# Calculate actual sample sizes
actual_sample_sizes = (
    fuel_df.groupby("Fuel")["Price (NGN/Litre)"]
    .count()
    .to_dict()
)

print("\nFuel price observation counts:")

for fuel in fuel_order:

    actual = actual_sample_sizes.get(fuel, 0)
    expected = expected_sample_sizes[fuel]

    print(f"{fuel}: {actual} observations")

    if actual != expected:

        raise ValueError(
            f"Sample size mismatch for {fuel}. "
            f"Expected {expected}, found {actual}."
        )

# Create chart
plt.figure(figsize=(10, 7))

ax = sns.boxplot(
    data=fuel_df,
    x="Fuel",
    y="Price (NGN/Litre)",
    order=fuel_order,
    palette=[
        MAIN_BLUE,
        LIGHT_BLUE,
        "mediumpurple"
    ],
    hue="Fuel",
    legend=False
)

# Include sample sizes directly in category labels
ax.set_xticklabels([
    f"{fuel}\n(n = {expected_sample_sizes[fuel]})"
    for fuel in fuel_order
])

plt.title(
    "Recorded Fuel Price Distributions",
    pad=28
)

plt.xlabel("Fuel Type and Available Observations")
plt.ylabel("Price (NGN per litre)")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "offgrid_fuel_price_distribution.png",
    bbox_inches="tight"
)

plt.show()
plt.close()

print("Saved: offgrid_fuel_price_distribution.png")


# ==========================================================
# 7. FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 60)

print("OFF-GRID VISUALISATION SUMMARY")
print("-" * 60)

chart_files = [
    "offgrid_settlements_by_lga.png",
    "offgrid_grid_presence.png",
    "offgrid_grid_functionality.png",
    "offgrid_generator_usage.png",
    "offgrid_grid_presence_by_lga.png",
    "offgrid_fuel_price_distribution.png"
]

for number, filename in enumerate(chart_files, start=1):

    file_path = OUTPUT_DIR / filename

    if file_path.exists():

        print(f"{number}. SUCCESS: {filename}")

    else:

        print(f"{number}. MISSING: {filename}")

print("\nAll six off-grid visualisation tasks completed.")
print(f"Charts saved in: {OUTPUT_DIR}")

print("=" * 60)
