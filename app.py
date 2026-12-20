
import json
from pathlib import Path

import streamlit as st
import pandas as pd
import geopandas as gpd
import plotly.express as px
import folium

from streamlit_folium import st_folium


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Nigeria Electrification Atlas",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# 2. PROJECT PATHS AND CONSTANTS
# ============================================================

PROJECT_DIR = Path(__file__).resolve().parent

OUTPUT_DIR = PROJECT_DIR / "outputs"
CLEANED_DIR = PROJECT_DIR / "data" / "cleaned"

CSV_FILE = OUTPUT_DIR / "unified_electricity_inventory.csv"
GPKG_FILE = OUTPUT_DIR / "unified_electricity_inventory.gpkg"

GPKG_LAYER = "electricity_infrastructure"

MV_NAME = "MV Distribution Lines"
HV_NAME = "HV Transmission Lines"
OFFGRID_NAME = "Off-grid Settlement Survey"
MINIGRID_NAME = "Mini-grids"

ASSET_TYPES = [
    "MV Distribution Line",
    "HV Transmission Line",
    "Off-grid Settlement",
    "Mini-grid",
]

SOURCE_NAMES = [
    MV_NAME,
    HV_NAME,
    OFFGRID_NAME,
    MINIGRID_NAME,
]

COLORS = {
    "MV Distribution Line": "#2878B5",
    "HV Transmission Line": "#8E44AD",
    "Mini-grid": "#239B56",
    "Off-grid Settlement": "#E67E22",
}

CHART_TEMPLATE = "plotly_white"


# ============================================================
# 3. LOAD DATA
# ============================================================

@st.cache_data
def load_data():

    return pd.read_csv(
        CSV_FILE,
        low_memory=False,
    )


@st.cache_data
def load_spatial_data():

    gdf = gpd.read_file(
        GPKG_FILE,
        layer=GPKG_LAYER,
    )

    if gdf.crs is None:
        raise ValueError("The spatial dataset has no CRS.")

    return gdf


@st.cache_data
def load_original_attributes(source_name):

    df = load_data()

    subset = df[
        df["source_dataset"] == source_name
    ].copy()

    records = []

    for value in subset["source_attributes"]:

        try:
            records.append(json.loads(value))
        except (TypeError, ValueError):
            records.append({})

    return pd.DataFrame(records)


if not CSV_FILE.exists():

    st.error(f"Integrated CSV not found: {CSV_FILE}")
    st.stop()


if not GPKG_FILE.exists():

    st.error(f"Integrated GeoPackage not found: {GPKG_FILE}")
    st.stop()


try:

    df = load_data()
    spatial_data = load_spatial_data()

except Exception as error:

    st.error(f"Unable to load project data: {error}")
    st.stop()


# ============================================================
# 4. GENERAL HELPER FUNCTIONS
# ============================================================

def get_source_data(source_name):

    return df[
        df["source_dataset"] == source_name
    ].copy()


def get_raw_data(source_name):

    return load_original_attributes(source_name)


def safe_numeric(series):

    return pd.to_numeric(
        series,
        errors="coerce",
    )


def numeric_from_text(series):

    extracted = (
        series.astype(str)
        .str.extract(r"(\d+(?:\.\d+)?)")[0]
    )

    return pd.to_numeric(
        extracted,
        errors="coerce",
    )


def show_metric_row(metrics):

    columns = st.columns(len(metrics))

    for column, (label, value) in zip(columns, metrics):

        column.metric(label, value)


def show_chart(fig, height=None):

    fig.update_layout(
        template=CHART_TEMPLATE,
        title_x=0.02,
        margin=dict(
            l=25,
            r=25,
            t=65,
            b=35,
        ),
    )

    if height:
        fig.update_layout(height=height)

    st.plotly_chart(
        fig,
        use_container_width=True,
    )


def show_bar(
    data,
    x,
    y,
    title,
    horizontal=False,
    color=None,
):

    if data.empty:
        st.info("No records available for this chart.")
        return

    fig = px.bar(
        data,
        x=x,
        y=y,
        title=title,
        orientation="h" if horizontal else "v",
        color=color,
        template=CHART_TEMPLATE,
    )

    show_chart(fig)


def show_pie(data, names, values, title):

    if data.empty:
        st.info("No records available for this chart.")
        return

    fig = px.pie(
        data,
        names=names,
        values=values,
        title=title,
        hole=0.48,
    )

    show_chart(fig)


def show_download_button(data, filename):

    csv = data.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download CSV",
        data=csv,
        file_name=filename,
        mime="text/csv",
    )


def show_original_data(source_name):

    original = get_raw_data(source_name)

    st.dataframe(
        original,
        use_container_width=True,
        hide_index=True,
    )

    show_download_button(
        original,
        source_name.lower().replace(" ", "_") + ".csv",
    )


# ============================================================
# 5. SIDEBAR NAVIGATION
# ============================================================

st.sidebar.title("⚡ Nigeria Electrification Atlas")

st.sidebar.caption(
    "Electricity Infrastructure Analytics Platform"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Interactive GIS Map",
        "MV Distribution",
        "HV Transmission",
        "Mini-grids",
        "Off-grid Settlements",
        "Data Quality",
        "Data Explorer",
        "Methodology & Data Dictionary",
    ],
)

st.sidebar.divider()

st.sidebar.subheader("Project Information")

st.sidebar.caption(
    "Data source: Nigeria Electrification Atlas"
)

st.sidebar.caption(
    f"Total integrated records: {len(df):,}"
)

st.sidebar.caption(
    "Built with Python, Pandas, GeoPandas, "
    "Plotly, Folium and Streamlit."
)


# ============================================================
# 6. OVERVIEW
# ============================================================

if page == "Overview":

    st.title("Nigeria Electrification Atlas")

    st.write(
        "An interactive data analytics platform for exploring "
        "electricity distribution lines, transmission networks, "
        "mini-grids and off-grid settlements."
    )

    st.caption(
        "Explore infrastructure records, geographical patterns, "
        "dataset characteristics and data quality."
    )

    st.divider()

    mv_count = len(get_source_data(MV_NAME))
    hv_count = len(get_source_data(HV_NAME))
    offgrid_count = len(get_source_data(OFFGRID_NAME))
    minigrid_count = len(get_source_data(MINIGRID_NAME))

    show_metric_row([
        ("Total Records", f"{len(df):,}"),
        ("MV Distribution Lines", f"{mv_count:,}"),
        ("HV Transmission Lines", f"{hv_count:,}"),
        ("Mini-grids", f"{minigrid_count:,}"),
        ("Off-grid Settlements", f"{offgrid_count:,}"),
    ])

    st.divider()

    left, right = st.columns(2)

    with left:

        summary = (
            df["asset_type"]
            .value_counts()
            .rename_axis("Infrastructure")
            .reset_index(name="Records")
        )

        show_pie(
            summary,
            "Infrastructure",
            "Records",
            "Infrastructure Composition",
        )

    with right:

        summary = (
            df["source_dataset"]
            .value_counts()
            .rename_axis("Dataset")
            .reset_index(name="Records")
        )

        show_bar(
            summary,
            "Records",
            "Dataset",
            "Records by Source Dataset",
            horizontal=True,
        )

    st.divider()

    st.subheader("Infrastructure Inventory")

    inventory = (
        df.groupby(
            ["source_dataset", "asset_type"],
            dropna=False,
        )
        .size()
        .reset_index(name="Record Count")
    )

    st.dataframe(
        inventory,
        use_container_width=True,
        hide_index=True,
    )

    st.subheader("Geographical Coverage")

    st.write(
        "The main distribution, mini-grid and settlement datasets "
        "focus on Rivers State. The HV transmission dataset includes "
        "routes extending beyond Rivers State."
    )

    st.info(
        "The 2,745 Rivers-focused records comprise 2,718 MV lines, "
        "4 mini-grids and 23 surveyed settlements. The additional "
        "14 HV transmission records bring the integrated inventory "
        "to 2,759 records. Records are not necessarily unique "
        "physical assets."
    )


# ============================================================
# 7. INTERACTIVE GIS MAP
# ============================================================

elif page == "Interactive GIS Map":

    st.title("Interactive Electricity Infrastructure Map")

    st.write(
        "Explore electricity infrastructure using interactive "
        "filters and geographical map layers."
    )

    st.caption(
        "Filter infrastructure by type, LGA and recorded condition."
    )

    # Infrastructure filter

    selected_layers = st.multiselect(
        "Infrastructure Type",
        ASSET_TYPES,
        default=[
            "MV Distribution Line",
            "Mini-grid",
            "Off-grid Settlement",
        ],
        key="map_asset_filter",
    )

    map_data = spatial_data[
        spatial_data["asset_type"].isin(selected_layers)
    ].copy()

    # LGA filter

    if "lga" in map_data.columns:

        lga_values = sorted(
            map_data["lga"]
            .dropna()
            .astype(str)
            .unique()
            .tolist()
        )

        selected_lga = st.selectbox(
            "Local Government Area",
            ["All LGAs"] + lga_values,
            key="map_lga_filter",
        )

        if selected_lga != "All LGAs":

            map_data = map_data[
                map_data["lga"].astype(str) == selected_lga
            ].copy()

    else:

        st.info(
            "LGA information is not available in the integrated dataset."
        )

    # Condition filter

    if "condition" in map_data.columns:

        condition_values = sorted(
            map_data["condition"]
            .dropna()
            .astype(str)
            .unique()
            .tolist()
        )

        if condition_values:

            selected_condition = st.selectbox(
                "Infrastructure Condition",
                ["All Conditions", "Missing"] + condition_values,
                key="map_condition_filter",
            )

            if selected_condition == "Missing":

                map_data = map_data[
                    map_data["condition"].isna()
                ].copy()

            elif selected_condition != "All Conditions":

                map_data = map_data[
                    map_data["condition"].astype(str)
                    == selected_condition
                ].copy()

        else:

            st.caption(
                "No recorded condition values are available "
                "for the selected infrastructure."
            )

    else:

        st.caption(
            "Condition information is not available in the integrated dataset."
        )

    st.divider()

    # Dynamic summary

    st.subheader("Filtered Infrastructure Summary")

    metric_columns = st.columns(4)

    for column, asset_type in zip(
        metric_columns,
        ASSET_TYPES,
    ):

        count = len(
            map_data[
                map_data["asset_type"] == asset_type
            ]
        )

        column.metric(
            asset_type,
            f"{count:,}",
        )

    st.metric(
        "Total Matching Records",
        f"{len(map_data):,}",
    )

    st.divider()

    # Map display

    if map_data.empty:

        st.warning(
            "No records match the selected filters. "
            "Try changing your selections."
        )

    else:

        rivers_data = map_data[
            map_data["asset_type"].isin([
                "MV Distribution Line",
                "Mini-grid",
                "Off-grid Settlement",
            ])
        ]

        if not rivers_data.empty:
            bounds = rivers_data.total_bounds
        else:
            bounds = map_data.total_bounds

        center_lat = (bounds[1] + bounds[3]) / 2
        center_lon = (bounds[0] + bounds[2]) / 2

        m = folium.Map(
            location=[center_lat, center_lon],
            zoom_start=10,
            tiles=None,
            control_scale=True,
        )

        folium.TileLayer(
            "OpenStreetMap",
            name="OpenStreetMap",
            overlay=False,
            control=True,
            show=True,
        ).add_to(m)

        # Tileless basemap option

        folium.TileLayer(
            tiles="",
            attr="No Basemap",
            name="No Basemap / Grid Only",
            overlay=False,
            control=True,
            show=False,
        ).add_to(m)

        # Independent infrastructure groups

        groups = {}

        for asset_type in ASSET_TYPES:

            groups[asset_type] = folium.FeatureGroup(
                name=asset_type,
                show=asset_type in selected_layers,
            )

        # Line features

        for asset_type in [
            "MV Distribution Line",
            "HV Transmission Line",
        ]:

            lines = map_data[
                map_data["asset_type"] == asset_type
            ]

            if not lines.empty:

                color = COLORS[asset_type]

                folium.GeoJson(
                    lines.to_json(),
                    style_function=lambda feature, c=color: {
                        "color": c,
                        "weight": (
                            2
                            if c == COLORS["MV Distribution Line"]
                            else 3
                        ),
                        "opacity": 0.8,
                    },
                    tooltip=folium.GeoJsonTooltip(
                        fields=["asset_type", "asset_name"],
                        aliases=["Infrastructure:", "Name:"],
                    ),
                ).add_to(groups[asset_type])

        # Point features

        point_data = map_data[
            map_data.geometry.geom_type.isin([
                "Point",
                "MultiPoint",
            ])
        ]

        for _, row in point_data.iterrows():

            geometry = row.geometry
            asset_type = row["asset_type"]

            if geometry.geom_type == "MultiPoint":
                points = list(geometry.geoms)
            else:
                points = [geometry]

            for point in points:

                if asset_type == "Mini-grid":

                    popup = (
                        f"Mini-grid: {row['asset_name']}<br>"
                        f"Capacity: {row.get('capacity_kw', 'Not recorded')} kW"
                    )

                    folium.Marker(
                        location=[point.y, point.x],
                        tooltip=str(row["asset_name"]),
                        popup=folium.Popup(
                            popup,
                            max_width=300,
                        ),
                        icon=folium.Icon(
                            color="green",
                            icon="bolt",
                        ),
                    ).add_to(groups[asset_type])

                elif asset_type == "Off-grid Settlement":

                    folium.CircleMarker(
                        location=[point.y, point.x],
                        radius=4,
                        color=COLORS[asset_type],
                        fill=True,
                        fill_color=COLORS[asset_type],
                        fill_opacity=0.85,
                        tooltip=str(row["asset_name"]),
                    ).add_to(groups[asset_type])

        for group in groups.values():
            group.add_to(m)

        folium.LayerControl(
            collapsed=False,
        ).add_to(m)

        st_folium(
            m,
            width=None,
            height=650,
            use_container_width=True,
            key="atlas_interactive_map",
            returned_objects=[],
        )

        st.caption(
            "Basemap attribution: © OpenStreetMap contributors. "
            "OpenStreetMap tile usage policies apply."
        )

    st.info(
        "Geographical proximity does not establish electrical "
        "connectivity. The map displays recorded features, not "
        "verified electrical network connections."
    )


# ============================================================
# 8. MV DISTRIBUTION ANALYSIS
# ============================================================

elif page == "MV Distribution":

    st.title("Medium Voltage Distribution Analysis")

    mv = get_source_data(MV_NAME)
    raw = get_raw_data(MV_NAME)

    st.metric(
        "MV Distribution Line Records",
        f"{len(mv):,}",
    )

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Line Classification")

        if "pline_name" in raw.columns:

            counts = (
                raw["pline_name"]
                .fillna("Missing")
                .value_counts()
                .rename_axis("Classification")
                .reset_index(name="Records")
            )

            show_bar(
                counts,
                "Classification",
                "Records",
                "MV and LV Classification",
            )

    with right:

        st.subheader("Line Condition")

        if "pline_cond" in raw.columns:

            counts = (
                raw["pline_cond"]
                .fillna("Missing")
                .value_counts()
                .rename_axis("Condition")
                .reset_index(name="Records")
            )

            show_pie(
                counts,
                "Condition",
                "Records",
                "Distribution Line Condition",
            )

    st.divider()

    if "pline_type" in raw.columns:

        st.subheader("Line Voltage Type")

        voltage_counts = (
            raw["pline_type"]
            .fillna("Missing")
            .value_counts()
            .rename_axis("Voltage Type")
            .reset_index(name="Records")
        )

        show_bar(
            voltage_counts,
            "Voltage Type",
            "Records",
            "Distribution Line Voltage Types",
        )

    left, right = st.columns(2)

    with left:

        if "pole_type" in raw.columns:

            counts = (
                raw["pole_type"]
                .fillna("Missing")
                .value_counts()
                .rename_axis("Pole Type")
                .reset_index(name="Records")
            )

            show_bar(
                counts,
                "Pole Type",
                "Records",
                "Distribution Pole Types",
            )

    with right:

        if "pole_condi" in raw.columns:

            counts = (
                raw["pole_condi"]
                .fillna("Missing")
                .value_counts()
                .rename_axis("Pole Condition")
                .reset_index(name="Records")
            )

            show_pie(
                counts,
                "Pole Condition",
                "Records",
                "Pole Condition Distribution",
            )

    st.divider()

    st.subheader("Original Dataset Attributes")

    show_original_data(MV_NAME)

    st.info(
        "Missing operator and voltage attributes in the source "
        "dataset have been preserved rather than invented."
    )


# ============================================================
# 9. HV TRANSMISSION ANALYSIS
# ============================================================

elif page == "HV Transmission":

    st.title("High Voltage Transmission Analysis")

    raw = get_raw_data(HV_NAME)

    st.metric(
        "HV Transmission Records",
        f"{len(raw):,}",
    )

    st.divider()

    if "volt" in raw.columns:

        raw["voltage_numeric"] = numeric_from_text(
            raw["volt"]
        )

        voltage_summary = (
            raw["voltage_numeric"]
            .value_counts()
            .sort_index()
            .rename_axis("Voltage (kV)")
            .reset_index(name="Records")
        )

        show_bar(
            voltage_summary,
            "Voltage (kV)",
            "Records",
            "Transmission Lines by Voltage",
        )

    if "km" in raw.columns:

        raw["km"] = safe_numeric(raw["km"])

        st.subheader("Transmission Route Lengths")

        if "name" in raw.columns:

            fig = px.bar(
                raw.sort_values(
                    "km",
                    ascending=True,
                ),
                x="km",
                y="name",
                orientation="h",
                color="volt" if "volt" in raw.columns else None,
                title="Transmission Route Lengths",
                labels={
                    "name": "Transmission Route",
                    "km": "Length (km)",
                },
            )

            show_chart(fig, height=550)

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Recorded Length",
            f"{raw['km'].sum():,.2f} km",
        )

        col2.metric(
            "Average Route Length",
            f"{raw['km'].mean():,.2f} km",
        )

        col3.metric(
            "Longest Route",
            f"{raw['km'].max():,.2f} km",
        )

    st.divider()

    st.subheader("Original HV Dataset Attributes")

    show_original_data(HV_NAME)

    st.info(
        "The HV dataset includes routes outside Rivers State. "
        "Its 14 records should not be interpreted as a Rivers-only "
        "transmission inventory."
    )


# ============================================================
# 10. MINI-GRID ANALYSIS
# ============================================================

elif page == "Mini-grids":

    st.title("Mini-grid Infrastructure Analysis")

    raw = get_raw_data(MINIGRID_NAME)

    st.metric(
        "Mini-grid Locations",
        f"{len(raw):,}",
    )

    st.divider()

    if "power_kw" in raw.columns:

        raw["power_kw"] = safe_numeric(
            raw["power_kw"]
        )

        total_capacity = raw["power_kw"].sum()
        average_capacity = raw["power_kw"].mean()
        highest_capacity = raw["power_kw"].max()

        show_metric_row([
            (
                "Total Installed Capacity",
                f"{total_capacity:,.1f} kW",
            ),
            (
                "Average Capacity",
                f"{average_capacity:,.2f} kW",
            ),
            (
                "Highest Capacity",
                f"{highest_capacity:,.1f} kW",
            ),
        ])

        if "community" in raw.columns:

            fig = px.bar(
                raw.sort_values(
                    "power_kw",
                    ascending=False,
                ),
                x="community",
                y="power_kw",
                title="Installed Capacity by Community",
                labels={
                    "community": "Community",
                    "power_kw": "Capacity (kW)",
                },
            )

            show_chart(fig)

    st.divider()

    left, right = st.columns(2)

    with left:

        if "status" in raw.columns:

            status = (
                raw["status"]
                .fillna("Missing")
                .value_counts()
                .rename_axis("Status")
                .reset_index(name="Records")
            )

            show_pie(
                status,
                "Status",
                "Records",
                "Mini-grid Operational Status",
            )

    with right:

        if "located" in raw.columns:

            location = (
                raw["located"]
                .fillna("Missing")
                .value_counts()
                .rename_axis("Location Confirmation")
                .reset_index(name="Records")
            )

            show_bar(
                location,
                "Location Confirmation",
                "Records",
                "Location Confirmation Status",
            )

    if "number_of_connections" in raw.columns:

        connections = safe_numeric(
            raw["number_of_connections"]
        )

        st.subheader("Connection Data Availability")

        show_metric_row([
            (
                "Recorded Connection Values",
                f"{connections.notna().sum():,}",
            ),
            (
                "Missing Connection Values",
                f"{connections.isna().sum():,}",
            ),
        ])

    st.divider()

    st.subheader("Original Mini-grid Dataset Attributes")

    show_original_data(MINIGRID_NAME)

    st.info(
        "Missing connection counts and fund types are retained "
        "as missing values. They are not assumed to be zero."
    )


# ============================================================
# 11. OFF-GRID SETTLEMENT ANALYSIS
# ============================================================

elif page == "Off-grid Settlements":

    st.title("Off-grid Settlement Survey Analysis")

    raw = get_raw_data(OFFGRID_NAME)

    st.metric(
        "Surveyed Settlements",
        f"{len(raw):,}",
    )

    st.divider()

    if "lga_name" in raw.columns:

        counts = (
            raw["lga_name"]
            .fillna("Missing")
            .value_counts()
            .rename_axis("LGA")
            .reset_index(name="Settlements")
        )

        show_bar(
            counts,
            "Settlements",
            "LGA",
            "Surveyed Settlements by LGA",
            horizontal=True,
        )

    left, right = st.columns(2)

    with left:

        if "grid_presence" in raw.columns:

            counts = (
                raw["grid_presence"]
                .fillna("Missing")
                .value_counts()
                .rename_axis("Grid Presence")
                .reset_index(name="Settlements")
            )

            show_pie(
                counts,
                "Grid Presence",
                "Settlements",
                "Reported Grid Presence",
            )

    with right:

        if "grid_functionality" in raw.columns:

            counts = (
                raw["grid_functionality"]
                .fillna("Missing")
                .value_counts()
                .rename_axis("Functionality")
                .reset_index(name="Settlements")
            )

            show_bar(
                counts,
                "Functionality",
                "Settlements",
                "Reported Grid Functionality",
            )

    # Generator usage

    generator_columns = [
        "generator_usage_household",
        "generator_usage_business",
    ]

    available_generator_columns = [
        column
        for column in generator_columns
        if column in raw.columns
    ]

    if available_generator_columns:

        st.divider()

        st.subheader("Generator Usage")

        left, right = st.columns(2)

        for index, column in enumerate(
            available_generator_columns
        ):

            counts = (
                raw[column]
                .fillna("Missing")
                .value_counts()
                .rename_axis("Usage Category")
                .reset_index(name="Settlements")
            )

            with [left, right][index]:

                show_bar(
                    counts,
                    "Usage Category",
                    "Settlements",
                    column.replace("_", " ").title(),
                )

    # Fuel prices

    fuel_columns = [
        "fuel_price_petrol",
        "fuel_price_diesel",
        "fuel_price_kerosene",
    ]

    available_fuel_columns = [
        column
        for column in fuel_columns
        if column in raw.columns
    ]

    if available_fuel_columns:

        st.divider()

        st.subheader("Fuel Price Analysis")

        fuel_records = []

        for column in available_fuel_columns:

            values = safe_numeric(
                raw[column]
            ).dropna()

            for value in values:

                fuel_records.append({
                    "Fuel": column.replace(
                        "fuel_price_", ""
                    ).title(),
                    "Price": value,
                })

        if fuel_records:

            fuel_df = pd.DataFrame(fuel_records)

            fig = px.box(
                fuel_df,
                x="Fuel",
                y="Price",
                color="Fuel",
                title="Reported Fuel Price Distribution",
                points="all",
            )

            show_chart(fig)

            st.caption(
                "Sample sizes differ by fuel type. "
                "These figures describe available survey responses."
            )

    st.divider()

    st.subheader("Original Settlement Survey Attributes")

    show_original_data(OFFGRID_NAME)

    st.info(
        "The survey contains 23 settlements across four LGAs. "
        "Results describe surveyed communities only and should "
        "not be generalised to every community in Rivers State."
    )


# ============================================================
# 12. DATA QUALITY
# ============================================================

elif page == "Data Quality":

    st.title("Data Quality and Validation")

    total_records = len(df)

    missing_geometry = int(
        spatial_data.geometry.isna().sum()
    )

    invalid_geometry = int(
        (
            spatial_data.geometry.notna()
            & ~spatial_data.geometry.is_valid
        ).sum()
    )

    empty_geometry = int(
        spatial_data.geometry.is_empty.sum()
    )

    show_metric_row([
        ("Total Records", f"{total_records:,}"),
        ("Missing Geometries", f"{missing_geometry:,}"),
        ("Invalid Geometries", f"{invalid_geometry:,}"),
        ("Empty Geometries", f"{empty_geometry:,}"),
    ])

    st.divider()

    st.subheader("Missing Values in Integrated Fields")

    fields = [
        "asset_name",
        "lga",
        "community",
        "voltage_kv",
        "capacity_kw",
        "length_km",
        "status",
        "condition",
    ]

    available_fields = [
        field for field in fields
        if field in df.columns
    ]

    missing_summary = (
        df[available_fields]
        .isna()
        .sum()
        .rename("Missing Records")
        .reset_index()
        .rename(columns={"index": "Field"})
    )

    missing_summary["Missing Percentage"] = (
        missing_summary["Missing Records"]
        / len(df)
        * 100
    ).round(2)

    st.dataframe(
        missing_summary,
        use_container_width=True,
        hide_index=True,
    )

    fig = px.bar(
        missing_summary,
        x="Field",
        y="Missing Percentage",
        title="Missing Data Percentage by Integrated Field",
    )

    show_chart(fig)

    st.divider()

    st.subheader("Geometry Types")

    geometry_summary = (
        spatial_data.geometry.geom_type
        .value_counts(dropna=False)
        .rename_axis("Geometry Type")
        .reset_index(name="Records")
    )

    st.dataframe(
        geometry_summary,
        use_container_width=True,
        hide_index=True,
    )

    st.subheader("Dataset Record Counts")

    source_summary = (
        df["source_dataset"]
        .value_counts()
        .rename_axis("Dataset")
        .reset_index(name="Records")
    )

    st.dataframe(
        source_summary,
        use_container_width=True,
        hide_index=True,
    )

    st.divider()

    st.subheader("Project Validation Results")

    validation_file = (
        CLEANED_DIR / "project_validation_summary.csv"
    )

    if validation_file.exists():

        validation = pd.read_csv(validation_file)

        st.dataframe(
            validation,
            use_container_width=True,
            hide_index=True,
        )

    else:

        st.warning(
            "The project validation summary file was not found."
        )

    st.info(
        "Missing values in integrated common fields may be expected "
        "because different infrastructure datasets contain different "
        "attributes. Missing values do not automatically indicate "
        "a data error."
    )


# ============================================================
# 13. DATA EXPLORER
# ============================================================

elif page == "Data Explorer":

    st.title("Electricity Infrastructure Data Explorer")

    st.write(
        "Search, filter, inspect and download records "
        "from the integrated infrastructure inventory."
    )

    filtered = df.copy()

    # Infrastructure filter

    selected_asset = st.selectbox(
        "Infrastructure Type",
        ["All"] + ASSET_TYPES,
        key="explorer_asset_filter",
    )

    if selected_asset != "All":

        filtered = filtered[
            filtered["asset_type"] == selected_asset
        ]

    # Source dataset filter

    selected_source = st.selectbox(
        "Source Dataset",
        ["All"] + SOURCE_NAMES,
        key="explorer_source_filter",
    )

    if selected_source != "All":

        filtered = filtered[
            filtered["source_dataset"] == selected_source
        ]

    # LGA filter

    if "lga" in filtered.columns:

        lga_values = sorted(
            filtered["lga"]
            .dropna()
            .astype(str)
            .unique()
            .tolist()
        )

        selected_lga = st.selectbox(
            "Local Government Area",
            ["All LGAs"] + lga_values,
            key="explorer_lga_filter",
        )

        if selected_lga != "All LGAs":

            filtered = filtered[
                filtered["lga"].astype(str) == selected_lga
            ]

    # Condition filter

    if "condition" in filtered.columns:

        condition_values = sorted(
            filtered["condition"]
            .dropna()
            .astype(str)
            .unique()
            .tolist()
        )

        if condition_values:

            selected_condition = st.selectbox(
                "Infrastructure Condition",
                ["All Conditions", "Missing"] + condition_values,
                key="explorer_condition_filter",
            )

            if selected_condition == "Missing":

                filtered = filtered[
                    filtered["condition"].isna()
                ]

            elif selected_condition != "All Conditions":

                filtered = filtered[
                    filtered["condition"].astype(str)
                    == selected_condition
                ]

    # Text search

    search_text = st.text_input(
        "Search by asset name, community or LGA",
        placeholder="Enter a name or location...",
        key="explorer_search",
    )

    if search_text:

        searchable_fields = [
            field
            for field in [
                "asset_name",
                "community",
                "lga",
            ]
            if field in filtered.columns
        ]

        searchable = (
            filtered[searchable_fields]
            .fillna("")
            .astype(str)
            .agg(" ".join, axis=1)
        )

        filtered = filtered[
            searchable.str.contains(
                search_text,
                case=False,
                regex=False,
            )
        ]

    # Results

    st.divider()

    st.metric(
        "Matching Records",
        f"{len(filtered):,}",
    )

    display_data = filtered.drop(
        columns=[
            "source_attributes",
            "geometry_wkt",
        ],
        errors="ignore",
    )

    st.dataframe(
        display_data,
        use_container_width=True,
        hide_index=True,
    )

    # Full download with traceability fields retained

    st.caption(
        "The displayed table hides internal traceability fields. "
        "The downloaded CSV retains the original source attributes "
        "and geometry WKT for further analysis."
    )

    st.download_button(
        label="Download Full Filtered Dataset (CSV)",
        data=filtered.to_csv(
            index=False
        ).encode("utf-8"),
        file_name="filtered_electricity_inventory.csv",
        mime="text/csv",
    )

    # Original source record inspection

    st.divider()

    st.subheader("Inspect Original Dataset Attributes")

    selected_original = st.selectbox(
        "Choose original dataset",
        SOURCE_NAMES,
        key="explorer_original_dataset",
    )

    original = get_raw_data(selected_original)

    if not original.empty:

        selected_index = st.number_input(
            "Select record row number",
            min_value=0,
            max_value=len(original) - 1,
            value=0,
            step=1,
        )

        st.dataframe(
            original.iloc[[int(selected_index)]].T.rename(
                columns={int(selected_index): "Value"}
            ),
            use_container_width=True,
        )


# ============================================================
# 14. METHODOLOGY AND DATA DICTIONARY
# ============================================================

elif page == "Methodology & Data Dictionary":

    st.title("Methodology and Data Dictionary")

    st.write(
        "This section explains how the electricity infrastructure "
        "datasets were cleaned, prepared, integrated and analysed."
    )

    st.divider()

    st.subheader("Project Datasets")

    dataset_info = pd.DataFrame([
        {
            "Dataset": MV_NAME,
            "Records": len(get_source_data(MV_NAME)),
            "Geometry": "MultiLineString",
            "Description": "Medium-voltage distribution infrastructure.",
        },
        {
            "Dataset": HV_NAME,
            "Records": len(get_source_data(HV_NAME)),
            "Geometry": "MultiLineString",
            "Description": "High-voltage transmission routes.",
        },
        {
            "Dataset": OFFGRID_NAME,
            "Records": len(get_source_data(OFFGRID_NAME)),
            "Geometry": "Point",
            "Description": "Surveyed off-grid and grid-served settlements.",
        },
        {
            "Dataset": MINIGRID_NAME,
            "Records": len(get_source_data(MINIGRID_NAME)),
            "Geometry": "Point",
            "Description": "Mini-grid infrastructure locations.",
        },
    ])

    st.dataframe(
        dataset_info,
        use_container_width=True,
        hide_index=True,
    )

    st.divider()

    st.subheader("Data Preparation Workflow")

    workflow = [
        "Inspect the original datasets and their structures.",
        "Identify missing values, duplicates and inconsistent attributes.",
        "Preserve original records and document quality issues.",
        "Create cleaned datasets and validation reports.",
        "Convert WKT geometries into GeoPandas geometries.",
        "Assign and transform coordinate reference systems where supported.",
        "Conduct spatial analysis, including nearest-feature and buffer analysis.",
        "Integrate the datasets into a unified electricity inventory.",
        "Develop visualisations and an interactive Streamlit application.",
    ]

    for number, step in enumerate(workflow, start=1):

        st.write(f"**{number}.** {step}")

    st.divider()

    st.subheader("Important Data Fields")

    dictionary = pd.DataFrame([
        {
            "Field": "asset_type",
            "Meaning": "Infrastructure category.",
        },
        {
            "Field": "asset_name",
            "Meaning": "Recorded infrastructure or feature name.",
        },
        {
            "Field": "source_dataset",
            "Meaning": "Original source dataset.",
        },
        {
            "Field": "lga",
            "Meaning": "Local Government Area, where available.",
        },
        {
            "Field": "community",
            "Meaning": "Community name, where available.",
        },
        {
            "Field": "voltage_kv",
            "Meaning": "Voltage in kilovolts, where available.",
        },
        {
            "Field": "capacity_kw",
            "Meaning": "Installed power capacity in kilowatts.",
        },
        {
            "Field": "length_km",
            "Meaning": "Recorded line length in kilometres.",
        },
        {
            "Field": "geometry",
            "Meaning": "Spatial representation of a feature.",
        },
        {
            "Field": "source_attributes",
            "Meaning": "Original source fields retained in JSON format.",
        },
    ])

    st.dataframe(
        dictionary,
        use_container_width=True,
        hide_index=True,
    )

    st.divider()

    st.subheader("Coordinate Reference System")

    st.write(
        "The spatial analysis uses WGS 84 geographic coordinates "
        "(EPSG:4326) for geographic representation. Distance and "
        "buffer analysis for the Rivers State mini-grid study used "
        "WGS 84 / UTM Zone 32N (EPSG:32632) to work in metres."
    )

    st.divider()

    st.subheader("Spatial Analysis Limitations")

    limitations = [
        "A line passing near a mini-grid does not prove an electrical connection.",
        "A buffer measures geographic proximity, not network connectivity.",
        "The 500-metre buffer analysis is a proximity assessment.",
        "The HV transmission dataset covers areas beyond Rivers State.",
        "Missing source attributes have not been fabricated or automatically replaced.",
        "Survey findings represent the surveyed settlements, not all communities in Rivers State.",
        "Repeated geometries may represent separate records or circuits and have been preserved.",
    ]

    for limitation in limitations:

        st.write(f"- {limitation}")

    st.info(
        "The original source attributes are retained to support "
        "traceability and further investigation."
    )


# ============================================================
# 15. FOOTER
# ============================================================

st.divider()

st.caption(
    "Nigeria Electrification Atlas | "
    "Python • Pandas • GeoPandas • Plotly • Folium • Streamlit"
)

st.caption(
    "An electricity infrastructure data preparation, "
    "spatial analysis and visualisation project."
)
