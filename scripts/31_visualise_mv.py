
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# 1. Define project paths
project_folder = Path(__file__).resolve().parent.parent

data_file = (
    project_folder
    / "data"
    / "cleaned"
    / "mv_distribution_lines_cleaned.csv"
)

output_folder = project_folder / "outputs" / "figures"
output_folder.mkdir(parents=True, exist_ok=True)

# 2. Load the cleaned dataset
df = pd.read_csv(data_file)

print("MV Distribution Lines Visualisation")
print("-----------------------------------")
print(f"Total records: {len(df)}")

# 3. Set visual style
sns.set_theme(style="whitegrid")

# 4. Define charts
charts = {
    "pline_name": {
        "title": "Distribution Line Classification",
        "xlabel": "Line Classification",
        "filename": "mv_line_classification.png"
    },
    "pline_type": {
        "title": "Distribution Line Voltage Type",
        "xlabel": "Voltage Type",
        "filename": "mv_line_voltage_type.png"
    },
    "pline_cond": {
        "title": "Distribution Line Condition",
        "xlabel": "Line Condition",
        "filename": "mv_line_condition.png"
    },
    "pole_type": {
        "title": "Distribution Pole Type",
        "xlabel": "Pole Type",
        "filename": "mv_pole_type.png"
    },
    "pole_condi": {
        "title": "Distribution Pole Condition",
        "xlabel": "Pole Condition",
        "filename": "mv_pole_condition.png"
    }
}

# 5. Generate charts
for column, details in charts.items():

    title = details["title"]
    xlabel = details["xlabel"]
    filename = details["filename"]

    # Count categories, including missing values
    values = df[column].astype("object").fillna("Missing")
    counts = values.value_counts()

    # Sort valid categories by frequency
    # Keep Missing at the end
    if "Missing" in counts.index:
        missing_count = counts.loc["Missing"]

        counts = counts.drop("Missing").sort_values(
            ascending=False
        )

        counts.loc["Missing"] = missing_count

    # Calculate percentages using all records
    percentages = (counts / len(df)) * 100

    # Assign colours
    colours = []

    for category in counts.index:
        if category == "Missing":
            colours.append("lightgrey")
        elif category == "BAD":
            colours.append("indianred")
        else:
            colours.append("steelblue")

    # Create chart
    fig, ax = plt.subplots(figsize=(9, 5))

    sns.barplot(
        x=counts.index,
        y=counts.values,
        hue=counts.index,
        palette=colours,
        legend=False,
        ax=ax
    )

    # Add count and percentage labels
    for position, (count, percentage) in enumerate(
        zip(counts.values, percentages.values)
    ):
        ax.text(
            position,
            count,
            f"{count:,} ({percentage:.1f}%)",
            ha="center",
            va="bottom",
            fontsize=10
        )

    # Add titles and labels
    ax.set_title(title, fontsize=14, pad=15)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Number of Records")

    # Create space above bars for labels
    ax.set_ylim(0, max(counts.values) * 1.15)

    plt.tight_layout()

    # Save chart
    save_path = output_folder / filename

    fig.savefig(
        save_path,
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close(fig)

    print(f"Saved: {filename}")

print("\nAll five improved charts generated successfully.")
