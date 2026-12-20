# Nigeria Electrification Atlas

## Electricity Infrastructure Data Cleaning, Integration and Geospatial Analysis

[![Live Dashboard](https://img.shields.io/badge/Streamlit-Live%20Dashboard-FF4B4B?logo=streamlit&logoColor=white)](https://benfyne-nigeria-electrification-atlas-app-njedby.streamlit.app/)
[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-181717?logo=github)](https://github.com/benfyne/nigeria-electrification-atlas)
[![Python](https://img.shields.io/badge/Python-Data%20Analysis-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![GeoPandas](https://img.shields.io/badge/GeoPandas-Geospatial%20Analysis-139C5A)](https://geopandas.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Interactive%20Dashboard-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)

---

## 🚀 Explore the Project

**Live Interactive Dashboard**

[Launch the Nigeria Electrification Atlas](https://benfyne-nigeria-electrification-atlas-app-njedby.streamlit.app/)

**Source Code and Project Files**

[View the GitHub Repository](https://github.com/benfyne/nigeria-electrification-atlas)

---

## 1. Project Overview

The Nigeria Electrification Atlas is a practical data analytics and geospatial analysis project focused on electricity infrastructure datasets.

The project explores how Python-based data analytics and Geographic Information Systems (GIS) techniques can be applied to electricity infrastructure information to support data preparation, quality assessment, exploratory analysis, spatial investigation and interactive visualisation.

Four datasets covering medium-voltage distribution lines, high-voltage transmission lines, off-grid settlements and mini-grid infrastructure were examined and processed.

The work involved inspecting raw datasets, identifying data quality issues, developing cleaning procedures, preserving original source information, conducting exploratory data analysis, creating visualisations and applying geospatial techniques using GeoPandas.

The four datasets were subsequently integrated into a unified electricity infrastructure inventory containing 2,759 records.

An interactive Streamlit dashboard was also developed to allow users to explore the datasets, examine infrastructure locations, view analytical summaries and download selected data.

The project brings together:

- Data inspection and profiling.
- Data cleaning and preparation.
- Data quality assessment and validation.
- Exploratory data analysis (EDA).
- Statistical summaries and data visualisation.
- Geospatial data preparation and analysis.
- Coordinate reference system (CRS) management.
- Spatial proximity and buffer analysis.
- Multi-dataset integration.
- Interactive dashboard development.

## 2. Project Objectives

The main objectives are to:

1. Inspect and understand the structure and characteristics of electricity infrastructure datasets.
2. Identify missing values, duplicate records, inconsistent classifications and unusual observations.
3. Clean and prepare datasets while preserving original source information.
4. Create quality review files and issue logs to document identified data problems.
5. Perform exploratory data analysis to understand infrastructure characteristics and distributions.
6. Develop visualisations that communicate relevant patterns and findings.
7. Apply GeoPandas to prepare, inspect and analyse geographical data.
8. Investigate the spatial relationship between mini-grid locations and medium-voltage distribution lines.
9. Integrate multiple infrastructure datasets into a unified inventory.
10. Build an interactive dashboard for geographical and analytical exploration.
11. Document the methodology, assumptions, limitations and data quality considerations.

## 3. Dataset Description

The project uses four electricity infrastructure datasets obtained from the Nigeria Electrification Atlas.

### 3.1 Dataset Summary

| Dataset | Raw Records | Raw Columns | Description |
|---|---:|---:|---|
| MV Distribution Lines | 2,718 | 11 | Medium-voltage distribution infrastructure |
| HV Transmission Lines | 14 | 5 | High-voltage transmission routes |
| Off-grid Settlement Survey | 23 | 107 | Survey information for selected off-grid settlements |
| Mini-grids | 4 | 15 | Mini-grid infrastructure records |
| **Total** | **2,759** | - | **Four integrated datasets** |

The main distribution, mini-grid and settlement datasets focus on Rivers State. The HV transmission dataset contains routes extending beyond Rivers State.

### 3.2 Medium-Voltage Distribution Lines

The MV distribution dataset contains 2,718 records describing distribution infrastructure.

Important attributes include:

- Distribution line names and classifications.
- Line types and voltage information.
- Line condition.
- Pole types and conditions.
- Substation information.
- Geographical geometry.

The dataset was investigated for missing values, repeated geometries, inconsistent classifications and unusual text values.

### 3.3 High-Voltage Transmission Lines

The HV transmission dataset contains 14 transmission line records.

Important attributes include:

- Transmission route names.
- Voltage ratings.
- Recorded route lengths.
- Geographical geometry.

The dataset contains 132 kV and 330 kV transmission routes.

Repeated geometries were investigated and preserved because separate records may represent different circuits sharing geographical routes. The source information alone was not treated as sufficient proof of the physical circuit arrangement.

### 3.4 Off-grid Settlement Survey

The off-grid settlement dataset contains 23 settlement records and 107 original columns.

It includes information relating to:

- Settlement names and locations.
- Local Government Areas.
- Grid presence and connection status.
- Grid functionality.
- Distance to electricity infrastructure.
- Household and business generator usage.
- Fuel prices.
- Household and community characteristics.
- Primary income sources.
- Agricultural activities.
- Commercial and social infrastructure.

The dataset required additional investigation because of its wide structure, missing values, inconsistent text categories and unusual observations.

### 3.5 Mini-grid Dataset

The mini-grid dataset contains four infrastructure records located in Etche LGA, Rivers State.

Important attributes include:

- Mini-grid project and community names.
- Ownership.
- Generation technology.
- Installed power capacity.
- Operational status.
- Number of connections.
- Location information.
- Latitude and longitude.
- Geographical geometry.

The four recorded mini-grids are solar-powered, existing, GVE-owned and classified as operational in the source dataset.

## 4. Tools and Technologies

| Technology | Application |
|---|---|
| Python | Programming and analytical workflows |
| Pandas | Data cleaning, manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Static data visualisation |
| Seaborn | Statistical visualisation |
| GeoPandas | Geospatial data preparation and analysis |
| Shapely | Geometric operations |
| PyProj | Coordinate reference system transformations |
| Pyogrio | Geospatial data input and output |
| Plotly | Interactive charts |
| Folium | Interactive geographical maps |
| Streamlit | Interactive dashboard development |
| Streamlit-Folium | Embedding interactive maps in Streamlit |
| PyDeck | Geospatial visualisation support |
| Git | Version control |
| GitHub | Source code hosting and project publication |

**Development environment:** Visual Studio Code, Python virtual environment and PowerShell.

## 5. Project Workflow

The project was completed through a structured analytical workflow.

### Phase 1: Data Inspection and Profiling

Each raw dataset was inspected to understand:

- Number of records and columns.
- Column names and data types.
- Missing values.
- Unique values and categorical distributions.
- Duplicate records.
- Geographical information.
- Unusual or inconsistent observations.

### Phase 2: Data Cleaning and Preparation

Separate Python scripts were developed to clean the four datasets.

The cleaning process included:

- Standardising relevant column names.
- Correcting identified structural issues.
- Converting appropriate fields into suitable data types.
- Preserving original source attributes.
- Creating additional analytical and quality-control fields.
- Exporting cleaned datasets separately from the raw source files.

Missing information was not automatically replaced with assumed values.

### Phase 3: Data Quality Assessment

Quality investigations were conducted to identify and document issues such as:

- Missing attributes.
- Repeated geometries.
- Inconsistent text classifications.
- Suspicious numerical values.
- Incomplete infrastructure descriptions.
- Potential coordinate and location verification requirements.

Quality review files and issue logs were generated for relevant datasets.

### Phase 4: Exploratory Data Analysis

Exploratory analysis was performed to understand the characteristics and distributions of the infrastructure records.

This included categorical summaries, numerical statistics, missing-value investigations, frequency distributions and comparisons between selected attributes.

### Phase 5: Data Visualisation

Charts were developed to communicate the findings from the four datasets.

### Phase 6: Geospatial Analysis

GeoPandas and Shapely were used to inspect geographical geometries, assign and transform coordinate reference systems, calculate distances, create buffers and clip distribution line geometries.

### Phase 7: Dataset Integration

The four cleaned datasets were integrated into a unified geospatial electricity infrastructure inventory.

### Phase 8: Interactive Dashboard Development

A nine-section Streamlit dashboard was developed to make the datasets and analytical results accessible through an interactive interface.

## 6. Data Cleaning and Quality Assessment

### 6.1 MV Distribution Lines

The raw MV dataset contained 2,718 records and 11 columns.

Key findings from the quality investigation:

| Quality Check | Finding |
|---|---|
| Total records | 2,718 |
| Exact duplicate rows | 0 |
| Records with repeated geometries | 15 |
| Distinct repeated geometry values | 8 |
| Missing operator values | 2,718 |
| Missing voltage values | 2,718 |
| Missing substation values | 2,591 |
| Missing line condition values | 27 |
| Missing pole type values | 33 |
| Missing pole condition values | 44 |

Additional investigations identified potential classification inconsistencies and unusual substation text.

Repeated geometries and incomplete classifications were preserved and documented rather than automatically deleted or corrected.

**Output:** `data/cleaned/mv_distribution_lines_cleaned.csv`

### 6.2 HV Transmission Lines

The HV dataset contained 14 records and five original columns.

Key findings:

- No exact duplicate rows were identified.
- No repeated FID values were identified.
- Three repeated geometry groups were identified, involving six records.
- Seven records were classified as 132 kV and seven as 330 kV.
- Recorded route lengths ranged from approximately 6.66 km to 202.76 km.
- The sum of recorded route lengths was approximately 1,113.05 km.

Repeated geometries were retained for further interpretation rather than assumed to be duplicate records.

**Output:** `data/cleaned/hv_transmission_lines_cleaned.csv`

### 6.3 Off-grid Settlement Survey

The off-grid survey contained 23 records and 107 original columns.

Key findings:

| Quality Check | Finding |
|---|---|
| Total settlements | 23 |
| Local Government Areas | 4 |
| Exact duplicate rows | 0 |
| Repeated FID values | 0 |
| Fully empty columns | 7 |
| Missing grid distance values | 19 |
| Survey period | 19 April to 2 May 2022 |

The seven fully empty columns were retained rather than dropped.

Other issues investigated included:

- A suspicious `-97` value in `grid_year_built`.
- Inconsistent crop spellings.
- Differences in income-source terminology.
- Missing grid functionality responses.
- Categorical generator usage percentages.
- Incomplete grid-distance information.

These issues were documented without making unsupported corrections.

**Output:** `data/cleaned/offgrid_settlement_survey_cleaned.csv`

### 6.4 Mini-grid Dataset

The mini-grid dataset contained four records and 15 original columns.

Key findings:

| Attribute | Finding |
|---|---|
| Total records | 4 |
| Local Government Area | Etche |
| Generation technology | Solar |
| Ownership | GVE |
| Operational status | Operational |
| Installed capacity | 7–52 kW |
| Total installed capacity | 81 kW |
| Missing connection counts | 3 |
| Missing fund type values | 4 |
| Location confirmation flag | 3 records |

Additional quality flags were created to identify missing connection counts, missing funding information, location confirmation requirements and coordinate review requirements.

**Output:** `data/cleaned/minigrids_cleaned.csv`

### 6.5 Project-wide Validation

A dedicated validation script was developed to check all four cleaned datasets.

The validation process confirmed that all four datasets passed the implemented project validation checks.

**Validation script:** `scripts/28_validate_all_datasets.py`

**Validation output:** `data/cleaned/project_validation_summary.csv`

## 7. Exploratory Data Analysis and Key Findings

### 7.1 MV Distribution Infrastructure

The MV dataset contains 2,718 records.

**Distribution line classification:**

| Classification | Records | Percentage |
|---|---:|---:|
| MV | 1,292 | 47.5% |
| LV | 1,185 | 43.6% |
| BOTH | 230 | 8.5% |
| Missing | 11 | 0.4% |

**Line condition:**

| Condition | Records | Percentage |
|---|---:|---:|
| GOOD | 2,590 | 95.3% |
| BAD | 101 | 3.7% |
| Missing | 27 | 1.0% |

**Pole condition:**

| Condition | Records | Percentage |
|---|---:|---:|
| GOOD | 2,645 | 97.3% |
| BAD | 29 | 1.1% |
| Missing | 44 | 1.6% |

**Pole type:**

- Concrete: 2,681 records.
- Wooden: 3 records.
- Metal: 1 record.
- Missing: 33 records.

These percentages describe dataset records and should not automatically be interpreted as percentages of unique physical assets.

### 7.2 HV Transmission Infrastructure

The HV transmission dataset contains:

- Seven records classified as 132 kV.
- Seven records classified as 330 kV.
- 14 unique route names.
- Approximately 1,113.05 km in total recorded route length.

The dataset includes transmission routes beyond Rivers State, which is an important consideration when interpreting its geographical coverage.

### 7.3 Off-grid Settlements

The survey covers 23 communities across four Local Government Areas.

| LGA | Settlement Records |
|---|---:|
| Ahoada West | 11 |
| Khana | 6 |
| Abua/Odial | 5 |
| Oyigbo | 1 |
| **Total** | **23** |

**Grid presence:**

| Grid Presence Category | Records |
|---|---:|
| Connected to national grid | 10 |
| Not connected to national grid | 5 |
| No grid | 8 |
| **Total** | **23** |

Grid functionality responses included:

- Everything functional: 6 records.
- Never functional: 7 records.
- Missing responses: 10 records.

Among the 13 records with functionality responses, six reported everything functional and seven reported never functional. This is a limited survey sample and should not be interpreted as a statewide electricity reliability estimate.

### 7.4 Mini-grid Infrastructure

The four recorded mini-grid capacities are:

| Community | Installed Capacity |
|---|---:|
| Egbeke (Upgraded) | 52 kW |
| Umuode | 11 kW |
| Umuokwu | 11 kW |
| Umuagwu | 7 kW |
| **Total** | **81 kW** |

The average installed capacity across the four records is 20.25 kW.

All four records are classified as solar-powered, GVE-owned and operational in the source dataset.

## 8. Geospatial Analysis Using GeoPandas

Geospatial analysis was an important part of the project.

The objective was to transform geographical information into usable spatial datasets and investigate the geographical relationship between mini-grid locations and MV distribution infrastructure.

### 8.1 Geometry Inspection

The line datasets were inspected using GeoPandas and Shapely.

| Dataset | Records | Geometry Type |
|---|---:|---|
| MV Distribution Lines | 2,718 | MultiLineString |
| HV Transmission Lines | 14 | MultiLineString |
| Mini-grids | 4 | Point |
| Off-grid Settlements | 23 | Point |

The MV and HV datasets were stored as geometry text in their original CSV files. Their geometries were parsed for spatial analysis.

### 8.2 Coordinate Reference Systems

The geographical coordinates were interpreted using WGS 84 (EPSG:4326).

For distance and buffer calculations, the data was transformed into WGS 84 / UTM Zone 32N (EPSG:32632).

This projected coordinate system allowed the analysis to use metre-based distances.

### 8.3 Mini-grid Mapping

The four mini-grid locations were converted into GeoPandas Point geometries using their longitude and latitude attributes.

A geographical map was created to show the distribution of the recorded mini-grid locations.

**Output:** `outputs/figures/minigrid_locations_map.png`

### 8.4 Infrastructure Mapping

Separate maps were created for:

- MV distribution lines.
- HV transmission lines.
- Mini-grid locations.
- Combined mini-grid and MV distribution infrastructure.
- Wider Rivers State infrastructure coverage.

These visualisations helped examine the geographical distribution and spatial relationships of the available infrastructure records.

### 8.5 Nearest MV Distribution Line Analysis

The nearest MV distribution line was calculated for each mini-grid location.

| Mini-grid Location | Nearest MV Line Distance |
|---|---:|
| Umuode | 1.90 m |
| Umuokwu | 26.37 m |
| Egbeke (Upgraded) | 252.33 m |
| Umuagwu | 932.47 m |

The results show the geographical distance between each mini-grid location and its nearest recorded MV distribution line.

They do not establish whether a mini-grid is electrically connected to the identified distribution line.

**Output:** `data/cleaned/minigrid_nearest_mv_distances.csv`

**Map:** `outputs/figures/minigrids_distance_to_mv_map.png`

### 8.6 500-Metre Buffer Analysis

A 500-metre buffer was created around each mini-grid location.

The analysis investigated whether recorded MV distribution lines intersected these buffer areas.

| Mini-grid Location | MV Records within Buffer | Total Intersecting Line Length |
|---|---:|---:|
| Umuode | 2 | 1.5057 km |
| Umuokwu | 2 | 1.8920 km |
| Egbeke (Upgraded) | 1 | 0.8026 km |
| Umuagwu | 0 | 0 km |

Three of the four mini-grid locations had at least one recorded MV distribution line within 500 metres.

The combined length of the clipped MV line segments within the four buffers was approximately 4.2003 km.

**Outputs:**

- `data/cleaned/minigrid_500m_buffer_analysis.csv`
- `data/cleaned/mv_lines_clipped_to_minigrid_buffers.geojson`
- `data/cleaned/mv_lines_clipped_to_minigrid_buffers.csv`
- `data/cleaned/minigrid_clipped_mv_summary.csv`

**Visualisation:** `outputs/figures/minigrid_500m_buffer_analysis.png`

### 8.7 Spatial Analysis Limitation

Geographical proximity does not prove electrical connectivity.

The nearest-line and buffer analyses identify spatial relationships based on available geometries. They do not establish actual network connections, service availability, electrical capacity or the operational relationship between individual mini-grids and distribution lines.

## 9. Dataset Integration

The four cleaned datasets were integrated into a unified electricity infrastructure inventory.

### Integration Summary

| Dataset | Integrated Records |
|---|---:|
| MV Distribution Lines | 2,718 |
| HV Transmission Lines | 14 |
| Off-grid Settlement Survey | 23 |
| Mini-grids | 4 |
| **Total** | **2,759** |

The unified inventory contains:

- 2,732 MultiLineString geometries.
- 27 Point geometries.
- 19 common and source-traceability fields.
- A common coordinate reference system of EPSG:4326.

The integration process retained original source attributes within a `source_attributes` field to support traceability.

Because the four source datasets describe different types of infrastructure, not every field is applicable to every record. Consequently, the unified inventory contains missing values in several common fields.

**Integration script:** `scripts/51_integrate_electricity_datasets.py`

**Outputs:**

- `outputs/unified_electricity_inventory.csv`
- `outputs/unified_electricity_inventory.gpkg`
- `outputs/integration_dataset_summary.csv`

## 10. Data Visualisation Outputs

The project produced multiple static visualisations to communicate the results of exploratory and geospatial analysis.

### MV Distribution Visualisations

- `mv_line_classification.png`
- `mv_line_voltage_type.png`
- `mv_line_condition.png`
- `mv_pole_type.png`
- `mv_pole_condition.png`
- `mv_distribution_lines_map.png`

### HV Transmission Visualisations

- `hv_voltage_distribution.png`
- `hv_transmission_line_lengths.png`
- `hv_transmission_lines_map.png`
- `advanced_hv_transmission_map.png`

### Off-grid Settlement Visualisations

- `offgrid_settlements_by_lga.png`
- `offgrid_grid_presence.png`
- `offgrid_grid_functionality.png`
- `offgrid_generator_usage.png`
- `offgrid_grid_presence_by_lga.png`
- `offgrid_fuel_price_distribution.png`

### Mini-grid Visualisations

- `minigrid_locations_map.png`
- `minigrids_summary.png`
- `minigrids_distance_to_mv_map.png`
- `minigrids_with_mv_lines.png`
- `minigrid_500m_buffer_analysis.png`

### Integrated Infrastructure Visualisations

- `advanced_rivers_infrastructure_maps.png`
- `advanced_hv_transmission_map.png`

All generated figures are stored in `outputs/figures/`.

## 11. Interactive Streamlit Dashboard

An interactive Streamlit application was developed to make the project's datasets and analytical outputs accessible through a single interface.

**[Launch the Live Dashboard](https://benfyne-nigeria-electrification-atlas-app-njedby.streamlit.app/)**

The dashboard contains nine main sections.

| Section | Description |
|---|---|
| 1. Overview | Project summary and integrated infrastructure statistics |
| 2. Interactive GIS Map | Geographical exploration of infrastructure layers |
| 3. MV Distribution | Distribution line classifications, voltage types and conditions |
| 4. HV Transmission | Transmission routes, voltage ratings and route lengths |
| 5. Mini-grids | Mini-grid locations, ownership, technology and capacity |
| 6. Off-grid Settlements | Settlement characteristics, grid presence and survey information |
| 7. Data Quality | Validation results, missing information and quality issues |
| 8. Data Explorer | Filterable data tables and CSV downloads |
| 9. Methodology and Data Dictionary | Project methodology, field descriptions and analytical context |

### Dashboard Features

- Interactive geographical maps.
- Independent infrastructure map layers.
- Infrastructure type filters.
- Local Government Area filters.
- Condition filters.
- Interactive charts and analytical summaries.
- Searchable data tables.
- CSV download functionality.
- Data quality and validation summaries.
- Methodology and data dictionary documentation.
- Option to explore the map with or without a basemap.

The dashboard is deployed using Streamlit Community Cloud.

## 12. Project Directory Structure

```text
Nigeria_Electrification_Atlas_Project/
│
├── data/
│   ├── raw/
│   │   ├── nea-mv-distribution-lines-rivers.csv
│   │   ├── nea-hv-transmission-lines-rivers.csv
│   │   ├── nea-offgrid-settlement-survey-rivers.csv
│   │   └── nea-minigrids-rivers.csv
│   │
│   └── cleaned/
│       ├── mv_distribution_lines_cleaned.csv
│       ├── hv_transmission_lines_cleaned.csv
│       ├── offgrid_settlement_survey_cleaned.csv
│       ├── minigrids_cleaned.csv
│       ├── project_validation_summary.csv
│       ├── quality review files and issue logs
│       └── spatial analysis outputs
│
├── notebooks/
│   └── .gitkeep
│
├── scripts/
│   ├── 01_inspect_data.py
│   ├── ...
│   └── 52_advanced_electricity_infrastructure_maps.py
│
├── outputs/
│   ├── figures/
│   │   └── generated charts and maps
│   ├── unified_electricity_inventory.csv
│   ├── unified_electricity_inventory.gpkg
│   └── integration_dataset_summary.csv
│
├── app.py
├── README.md
├── DATA_SOURCES.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

The numbered scripts document the progression from initial data inspection and cleaning through exploratory analysis, geospatial analysis and dataset integration.

## 13. Running the Project Locally

### Requirements

- Python installed.
- Git installed.
- Visual Studio Code or another Python development environment.

### Step 1: Clone the repository

```bash
git clone https://github.com/benfyne/nigeria-electrification-atlas.git
```

### Step 2: Enter the project directory

```bash
cd nigeria-electrification-atlas
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Streamlit dashboard

```bash
python -m streamlit run app.py
```

The application will start locally, and Streamlit will display the local URL in the terminal.

## 14. Data Sources and Attribution

The project uses electricity infrastructure datasets from the Nigeria Electrification Atlas.

The original source datasets are retained in `data/raw/`, while processed datasets are stored in `data/cleaned/`.

Please consult [DATA_SOURCES.md](DATA_SOURCES.md) for dataset attribution, source information and licensing details.

## 15. Project Limitations and Considerations

The analysis is subject to limitations in the source datasets and the scope of the available information.

1. **Missing information:** Some datasets contain substantial missing attributes. These were documented rather than filled with unsupported assumptions.
2. **Geographical coverage:** The main distribution, mini-grid and settlement datasets focus on Rivers State, while the HV transmission dataset contains routes beyond the state.
3. **Survey coverage:** The off-grid settlement survey contains only 23 settlement records and should not be treated as a complete representation of all communities in Rivers State.
4. **Repeated geometries:** Repeated geometries were preserved where separate source records existed.
5. **Classification uncertainty:** Some infrastructure classifications and text values require further source verification.
6. **Coordinate reference systems:** The CRS used for spatial analysis was established from coordinate interpretation and investigation because the source metadata did not explicitly identify it.
7. **Spatial connectivity:** Proximity between a mini-grid and an MV distribution line does not establish electrical connectivity.
8. **Source accuracy:** The reliability of analytical results depends on the completeness, accuracy and consistency of the original datasets.
9. **Integration:** The unified inventory combines different infrastructure types. Missing values in common fields may reflect differences in source structure rather than data loss.

## 16. Conclusion

The Nigeria Electrification Atlas demonstrates a practical application of Python-based data analytics and geospatial techniques to electricity infrastructure data.

The project combines data inspection, cleaning, quality assessment, exploratory data analysis, visualisation, spatial analysis and dataset integration.

It also demonstrates how analytical outputs can be presented through an interactive dashboard, making infrastructure information easier to explore and interpret.

The work provides a foundation for further analysis involving electricity infrastructure mapping, spatial accessibility, network information and electrification planning, subject to the availability of more complete and verified data.

## 17. Author

**Bernard Fyneface**

Data Analytics | Python | GeoPandas | Geospatial Analysis | Data Visualisation

- **GitHub:** [@benfyne](https://github.com/benfyne)
- **Project Repository:** [Nigeria Electrification Atlas](https://github.com/benfyne/nigeria-electrification-atlas)
- **Live Dashboard:** [Nigeria Electrification Atlas Dashboard](https://benfyne-nigeria-electrification-atlas-app-njedby.streamlit.app/)