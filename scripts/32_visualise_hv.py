
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# 1. DEFINE PROJECT PATHS
# ==========================================

project_folder = Path(__file__).resolve().parent.parent

data_file = (
    project_folder
    / "data"
    / "cleaned"
    / "hv_transmission_lines_cleaned.csv"
)

output_folder = project_folder / "outputs" / "figures"
output_folder.mkdir(parents=True, exist_ok=True)

# ==========================================
# 2. LOAD CLEANED DATASET
# ==========================================

df = pd.read_csv(data_file)

print("HV Transmission Lines EDA and Visualisation")
print("-------------------------------------------")
print(f"Total records: {len(df)}")
print(f"Total columns: {len(df.columns)}")

# ==========================================
# 3. SET VISUAL STYLE
# ==========================================

sns.set_theme(style="whitegrid")

# ==========================================
# 4. VOLTAGE DISTRIBUTION
# ==========================================

voltage_counts = df["volt"].value_counts()

fig, ax = plt.subplots(figsize=(8, 5))

sns.barplot(
    x=voltage_counts.index,
    y=voltage_counts.values,
    hue=voltage_counts.index,
    palette="Blues",
    legend=False,
    ax=ax
)

for position, count in enumerate(voltage_counts.values):

    percentage = count / len(df) * 100

    ax.text(
        position,
        count,
        f"{count} ({percentage:.1f}%)",
        ha="center",
        va="bottom",
        fontsize=10
    )

ax.set_title(
    "HV Transmission Lines by Voltage",
    fontsize=14,
    pad=15
)

ax.set_xlabel("Voltage")
ax.set_ylabel("Number of Records")
ax.set_ylim(0, max(voltage_counts.values) * 1.2)

plt.tight_layout()

fig.savefig(
    output_folder / "hv_voltage_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close(fig)

print("Saved: hv_voltage_distribution.png")

# ==========================================
# 5. TRANSMISSION LINE LENGTH COMPARISON
# ==========================================

length_data = df.sort_values(
    by="km",
    ascending=True
)

fig, ax = plt.subplots(figsize=(11, 7))

sns.barplot(
    data=length_data,
    x="km",
    y="name",
    hue="name",
    palette="Blues_r",
    legend=False,
    ax=ax
)

for container in ax.containers:

    ax.bar_label(
        container,
        fmt="%.1f km",
        padding=3,
        fontsize=9
    )

ax.set_title(
    "HV Transmission Line Lengths",
    fontsize=14,
    pad=15
)

ax.set_xlabel("Length (km)")
ax.set_ylabel("Transmission Line")

plt.tight_layout()

fig.savefig(
    output_folder / "hv_transmission_line_lengths.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close(fig)

print("Saved: hv_transmission_line_lengths.png")

# ==========================================
# 6. REPEATED GEOMETRY ANALYSIS
# ==========================================

geometry_counts = df["geom"].value_counts()

repeated_geometries = geometry_counts[
    geometry_counts > 1
]

print("\nRepeated Geometry Analysis")
print("--------------------------")

print(f"Unique geometries: {df['geom'].nunique()}")

print(
    f"Repeated geometry groups: {len(repeated_geometries)}"
)

print(
    "Records involved in repeated geometries:",
    repeated_geometries.sum()
)

if not repeated_geometries.empty:

    print("\nRepeated Geometry Details:")

    repeated_records = df[
        df["geom"].isin(repeated_geometries.index)
    ].sort_values(
        by=["name"]
    )

    print(
        repeated_records[
            ["name", "volt", "km"]
        ].to_string(index=False)
    )

# ==========================================
# 7. SUMMARY STATISTICS
# ==========================================

print("\nTransmission Line Length Summary")
print("--------------------------------")

print(f"Shortest line: {df['km'].min():.2f} km")
print(f"Longest line: {df['km'].max():.2f} km")
print(f"Average length: {df['km'].mean():.2f} km")
print(f"Total recorded length: {df['km'].sum():.2f} km")

# ==========================================
# 8. COMPLETION
# ==========================================

print("\nHV visualisation completed successfully.")
