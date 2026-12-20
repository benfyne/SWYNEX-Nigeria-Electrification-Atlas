
import json
import re
from pathlib import Path

import pandas as pd
import geopandas as gpd
from shapely import wkt
from shapely.geometry import Point


# ==========================================================
# 1. PROJECT PATHS
# ==========================================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

CLEANED_DIR = PROJECT_DIR / "data" / "cleaned"
OUTPUT_DIR = PROJECT_DIR / "outputs"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

DATASETS = {
    "MV Distribution Lines": CLEANED_DIR / "mv_distribution_lines_cleaned.csv",
    "HV Transmission Lines": CLEANED_DIR / "hv_transmission_lines_cleaned.csv",
    "Off-grid Settlement Survey": CLEANED_DIR / "offgrid_settlement_survey_cleaned.csv",
    "Mini-grids": CLEANED_DIR / "minigrids_cleaned.csv",
}


# ==========================================================
# 2. HELPER FUNCTIONS
# ==========================================================

def first_available(row, candidates):
    """Return the first non-empty value from candidate columns."""

    for column in candidates:
        if column in row.index:
            value = row[column]

            if pd.notna(value) and str(value).strip():
                return value

    return None


def numeric_value(value):
    """Extract a numeric value where possible."""

    if value is None or pd.isna(value):
        return None

    match = re.search(r"-?\d+(?:\.\d+)?", str(value))

    if match:
        return float(match.group())

    return None


def parse_geometry(row):
    """Read WKT geometry or construct a point from coordinates."""

    geometry_text = first_available(row, ["geom", "geometry"])

    if geometry_text is not None:
        try:
            return wkt.loads(str(geometry_text))
        except Exception:
            pass

    longitude = numeric_value(
        first_available(row, ["lon", "longitude"])
    )

    latitude = numeric_value(
        first_available(row, ["lat", "latitude"])
    )

    if longitude is not None and latitude is not None:
        return Point(longitude, latitude)

    return None


# ==========================================================
# 3. LOAD AND INTEGRATE DATASETS
# ==========================================================

print("=" * 70)
print("NIGERIA ELECTRIFICATION ATLAS")
print("UNIFIED ELECTRICITY INFRASTRUCTURE INVENTORY")
print("=" * 70)

integrated_records = []
dataset_summary = []

for dataset_name, file_path in DATASETS.items():

    print(f"\nProcessing: {dataset_name}")

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    df = pd.read_csv(file_path, low_memory=False)

    print(f"Records loaded: {len(df):,}")
    print(f"Columns available: {len(df.columns)}")

    records_before = len(integrated_records)

    for index, row in df.iterrows():

        geometry = parse_geometry(row)

        # Identify the general asset type.
        if dataset_name == "MV Distribution Lines":
            asset_type = "MV Distribution Line"

        elif dataset_name == "HV Transmission Lines":
            asset_type = "HV Transmission Line"

        elif dataset_name == "Off-grid Settlement Survey":
            asset_type = "Off-grid Settlement"

        else:
            asset_type = "Mini-grid"

        # Extract common information without discarding
        # the original dataset attributes.
        record = {
            "record_id": f"{dataset_name}_{index + 1:05d}",

            "source_dataset": dataset_name,

            "source_id": first_available(
                row, ["FID", "fid", "id"]
            ),

            "asset_type": asset_type,

            "asset_name": first_available(
                row,
                [
                    "community",
                    "name",
                    "pline_name",
                    "project",
                ],
            ),

            "state": first_available(
                row,
                ["state_name", "statename", "state"],
            ),

            "lga": first_available(
                row,
                ["lga_name", "lganame", "lga"],
            ),

            "community": first_available(
                row, ["community"]
            ),

            "voltage_kv": numeric_value(
                first_available(
                    row, ["voltage_kv", "volt", "voltage"]
                )
            ),

            "capacity_kw": numeric_value(
                first_available(row, ["power_kw"])
            ),

            "length_km": numeric_value(
                first_available(row, ["km"])
            ),

            "status": first_available(
                row, ["status"]
            ),

            "condition": first_available(
                row, ["pline_cond", "condition"]
            ),

            "latitude": numeric_value(
                first_available(row, ["lat", "latitude"])
            ),

            "longitude": numeric_value(
                first_available(row, ["lon", "longitude"])
            ),

            "geometry_type": (
                geometry.geom_type if geometry is not None else None
            ),

            "geometry_wkt": (
                geometry.wkt if geometry is not None else None
            ),

            "source_attributes": json.dumps(
                row.to_dict(),
                default=str,
                ensure_ascii=False,
            ),

            "geometry": geometry,
        }

        integrated_records.append(record)

    dataset_count = len(integrated_records) - records_before

    dataset_summary.append({
        "dataset": dataset_name,
        "source_records": len(df),
        "integrated_records": dataset_count,
    })

    print(f"Records integrated: {dataset_count:,}")


# ==========================================================
# 4. CREATE UNIFIED DATAFRAME
# ==========================================================

print("\n" + "=" * 70)
print("CREATING UNIFIED INVENTORY")
print("=" * 70)

integrated_df = pd.DataFrame(integrated_records)

geometry_list = integrated_df.pop("geometry")

integrated_gdf = gpd.GeoDataFrame(
    integrated_df,
    geometry=geometry_list,
    crs="EPSG:4326",
)

print(f"\nTotal integrated records: {len(integrated_gdf):,}")
print(f"Total columns: {len(integrated_gdf.columns)}")
print(f"CRS: {integrated_gdf.crs}")


# ==========================================================
# 5. QUALITY CHECKS
# ==========================================================

print("\n" + "=" * 70)
print("INTEGRATED DATA QUALITY CHECKS")
print("=" * 70)

print("\nRecords by source:")
print(integrated_gdf["source_dataset"].value_counts())

print("\nRecords by asset type:")
print(integrated_gdf["asset_type"].value_counts())

print("\nGeometry types:")
print(integrated_gdf.geometry.geom_type.value_counts(dropna=False))

print("\nMissing geometries:")
print(integrated_gdf.geometry.isna().sum())

print("\nInvalid geometries:")
valid_geometries = integrated_gdf.geometry.dropna()
print((~valid_geometries.is_valid).sum())

print("\nMissing common fields:")
common_fields = [
    "asset_name",
    "lga",
    "community",
    "voltage_kv",
    "capacity_kw",
    "length_km",
]

print(integrated_gdf[common_fields].isna().sum())


# ==========================================================
# 6. SAVE UNIFIED CSV
# ==========================================================

print("\n" + "=" * 70)
print("SAVING INTEGRATED OUTPUTS")
print("=" * 70)

csv_output = OUTPUT_DIR / "unified_electricity_inventory.csv"

integrated_gdf.drop(columns="geometry").to_csv(
    csv_output,
    index=False,
)

print(f"\nCSV saved: {csv_output}")


# ==========================================================
# 7. SAVE SPATIAL GEOPACKAGE
# ==========================================================

gpkg_output = OUTPUT_DIR / "unified_electricity_inventory.gpkg"

integrated_gdf.to_file(
    gpkg_output,
    layer="electricity_infrastructure",
    driver="GPKG",
)

print(f"GeoPackage saved: {gpkg_output}")


# ==========================================================
# 8. SAVE DATASET SUMMARY
# ==========================================================

summary_df = pd.DataFrame(dataset_summary)

summary_output = OUTPUT_DIR / "integration_dataset_summary.csv"

summary_df.to_csv(
    summary_output,
    index=False,
)

print(f"Summary saved: {summary_output}")


# ==========================================================
# 9. FINAL SUMMARY
# ==========================================================

print("\n" + "=" * 70)
print("INTEGRATION COMPLETED")
print("=" * 70)

print("\nDataset integration summary:")
print(summary_df.to_string(index=False))

print(f"\nTotal records: {len(integrated_gdf):,}")

print("\nGenerated files:")
print(csv_output)
print(gpkg_output)
print(summary_output)

print("\nAll four datasets have been integrated.")
