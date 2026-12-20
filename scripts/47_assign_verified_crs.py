import pandas as pd
import geopandas as gpd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

FILES = {
    "MV Distribution Lines": "mv_distribution_lines_cleaned.csv",
    "HV Transmission Lines": "hv_transmission_lines_cleaned.csv"
}

for name, filename in FILES.items():

    path = PROJECT_DIR / "data" / "cleaned" / filename

    df = pd.read_csv(path)
    geometry = gpd.GeoSeries.from_wkt(df["geom"])

    gdf = gpd.GeoDataFrame(
        df,
        geometry=geometry,
        crs="EPSG:4326"
    )

    print(f"\n{name}")
    print("Assigned CRS:", gdf.crs)
    print("Records:", len(gdf))
    print("Bounds:", gdf.total_bounds)

print("\nCRS assignment completed.")