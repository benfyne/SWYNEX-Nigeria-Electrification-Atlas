# Nigeria Electrification Atlas
## Electricity Infrastructure Data Cleaning, Integration and Spatial Analysis

### Project Overview

The Nigeria Electrification Atlas is a data analytics and geospatial project focused on preparing, analysing and visualising electricity infrastructure data.

The project uses electricity infrastructure datasets covering distribution lines, transmission lines, mini-grids and off-grid settlements.

Python and geospatial tools were used to clean the datasets, investigate data quality, conduct exploratory data analysis, perform spatial analysis and integrate the datasets into a unified electricity infrastructure inventory.

An interactive Streamlit dashboard was developed to make the resulting data easier to explore.

### Project Objectives

- Inspect and understand electricity infrastructure datasets.
- Clean and prepare datasets while preserving original information.
- Identify missing values, duplicate records and inconsistent attributes.
- Perform exploratory data analysis and visualisation.
- Apply GeoPandas for geospatial data preparation and analysis.
- Investigate the geographical proximity of mini-grids and distribution lines.
- Integrate multiple datasets into a unified infrastructure inventory.
- Develop an interactive dashboard for data exploration.

### Datasets

The project uses four datasets:

| Dataset | Records | Description |
|---|---:|---|
| MV Distribution Lines | 2,718 | Medium-voltage distribution infrastructure |
| HV Transmission Lines | 14 | High-voltage transmission routes |
| Off-grid Settlement Survey | 23 | Survey information for selected settlements |
| Mini-grids | 4 | Mini-grid infrastructure records |
| **Total** | **2,759** | **Integrated records** |

The main distribution, mini-grid and settlement datasets focus on Rivers State. The transmission dataset includes routes extending beyond Rivers State.

### Tools and Technologies

- **Python:** Programming and data analysis.
- **Pandas:** Data manipulation and cleaning.
- **NumPy:** Numerical operations.
- **Matplotlib and Seaborn:** Data visualisation.
- **GeoPandas:** Geospatial data manipulation and analysis.
- **Shapely:** Geometric operations.
- **PyProj:** Coordinate reference system transformations.
- **Plotly:** Interactive charts.
- **Folium:** Interactive geographical maps.
- **Streamlit:** Interactive dashboard development.

### Project Workflow

1. **Data Inspection:** Examined the structure, columns, data types and characteristics of the four source datasets.
2. **Data Cleaning:** Investigated missing values, duplicates, inconsistent classifications and suspicious values.
3. **Data Quality Assessment:** Created quality review files, issue logs and validation reports.
4. **Exploratory Data Analysis:** Examined infrastructure classifications, line conditions, voltage types, settlement characteristics, mini-grid capacities and other relevant attributes.
5. **Data Visualisation:** Developed charts to communicate important findings.
6. **Geospatial Preparation:** Converted geographical information into spatial data structures using GeoPandas.
7. **Spatial Analysis:** Conducted coordinate transformations, nearest-feature analysis, buffer analysis and line clipping.
8. **Data Integration:** Combined the four datasets into a unified electricity infrastructure inventory.
9. **Dashboard Development:** Built an interactive Streamlit application for exploring the integrated data.

### Key Findings

- The MV distribution dataset contains 2,718 records, with 2,590 records classified as having GOOD line condition.
- The HV transmission dataset contains 14 records, including 132 kV and 330 kV routes.
- The off-grid settlement survey covers 23 communities across four Rivers State LGAs.
- The mini-grid dataset contains four recorded locations with a combined installed capacity of 81 kW.
- Three of the four mini-grid locations have an MV distribution line within a 500-metre geographical buffer.
- The nearest MV distribution line to Umuagwu was approximately 932.5 metres away.
- Several source attributes contain missing or incomplete information, which was preserved and documented rather than replaced with unsupported assumptions.

### Geospatial Analysis

The project uses WGS 84 (EPSG:4326) for geographical representation and WGS 84 / UTM Zone 32N (EPSG:32632) for the Rivers State distance and buffer analysis.

The spatial analysis includes:

- Mapping mini-grid locations.
- Mapping MV distribution lines.
- Mapping HV transmission routes.
- Overlaying mini-grid locations and MV distribution lines.
- Calculating the nearest MV distribution line to each mini-grid.
- Creating 500-metre buffers around mini-grid locations.
- Clipping MV distribution lines to the mini-grid buffer areas.

**Important:** Geographical proximity does not establish electrical connectivity. The analysis identifies spatial relationships, not verified network connections.

### Interactive Dashboard

The Streamlit dashboard provides:

1. Overview of the integrated infrastructure inventory.
2. Interactive GIS map with infrastructure filters.
3. MV distribution analysis.
4. HV transmission analysis.
5. Mini-grid analysis.
6. Off-grid settlement analysis.
7. Data quality and validation summaries.
8. Interactive data exploration and CSV downloads.
9. Methodology and data dictionary.

### Project Structure

```text
Nigeria_Electrification_Atlas_Project/
│
├── data/
│   ├── raw/
│   └── cleaned/
│
├── notebooks/
│
├── scripts/
│
├── outputs/
│   └── figures/
│
├── app.py
├── README.md
└── requirements.txt
```

### Running the Dashboard

Clone or download the repository, then open the project directory in your terminal.

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
python -m streamlit run app.py
```

### Project Limitations

- Some source datasets contain missing attributes.
- The HV transmission dataset extends beyond Rivers State.
- The settlement survey covers a limited number of communities.
- Repeated geometries were preserved where separate records existed.
- Some infrastructure classifications require further source verification.
- Spatial proximity must not be interpreted as proof of electrical connectivity.
- The analysis is limited by the completeness and accuracy of the supplied source datasets.

### Conclusion

This project demonstrates the application of Python-based data analytics and geospatial techniques to electricity infrastructure datasets.

It combines data cleaning, exploratory analysis, visualisation, spatial analysis, dataset integration and interactive dashboard development into one practical project.

### Author

**Bernard Fyneface**

Data Analytics | Python | Geospatial Analysis | Data Visualisation