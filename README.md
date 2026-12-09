# GeoPulse – Hyper-Local Retail Mobility Analytics

GeoPulse is a Flask-based analytics dashboard designed to explore Points of Interest (POI) and retail venue distribution across Mumbai. It provides interactive visualizations, category-based analysis, geographic insights, and venue-level exploration to help users understand the spatial distribution of venues.

> **Data Scope:** GeoPulse analyzes venue and POI records. It does not measure actual customer movement, live mobility, or customer footfall.

## Project Overview

GeoPulse uses Mumbai venue data collected from OpenStreetMap-related sources. The application combines data processing, category analysis, geographic exploration, and interactive venue search in a web-based dashboard.

### Key Features

- **Overview Dashboard:** Displays key dataset statistics and venue summaries.
- **Category Analytics:** Explores venue category distribution and highlights major categories.
- **Location Insights:** Visualizes geographic information using venue latitude and longitude.
- **Venue Explorer:** Supports searching and inspecting venue names, categories, and coordinates.
- **Interactive Filtering:** Provides category-based filtering and venue/category search.
- **Geographic Visualization:** Uses valid coordinates to explore the spatial distribution of venues.
- **CSV Export:** Allows users to download filtered venue data for further analysis.
- **Interactive Map:** Displays venue locations with map markers and clustering for easier exploration.

## Dataset Information

**Dataset:** `OSM_four_arc_merged_V3.csv`

**Dataset Location:** `data/raw/OSM_four_arc_merged_V3.csv`

The inspected dataset contains:

| Dataset Metric | Value |
|---|---:|
| Total records | 25,477 |
| Original columns | 9 |
| Unique venue names | 18,450 |
| Original category labels | 675 |
| Normalized category labels | 654 |
| Records with valid geographic coordinates | 24,353 |

### Main Dataset Columns

| Column | Description |
|---|---|
| `FID` | Feature identifier |
| `Venue` | Venue or point-of-interest name |
| `Venue Latitude` | Geographic latitude |
| `Venue Longitude` | Geographic longitude |
| `Category` | Original venue category |
| `News_length` | Associated text length |
| `Text_parsed` | Parsed text information |
| `Category_target` | Category target field |
| `Unnamed: 0` | Original dataset index column |

*Dataset statistics are based on the inspected source dataset and may change when the dataset is updated.*

## Technology Stack

- **Programming Language:** Python
- **Web Framework:** Flask
- **Data Processing:** Pandas
- **Frontend:** HTML, CSS, JavaScript
- **Charts:** Chart.js
- **Maps:** Leaflet.js
- **Map Clustering:** Leaflet MarkerCluster
- **Version Control:** Git and GitHub

## Project Structure

```text
GeoPulse_Hyper_Local_Retail_Mobility_Analytics/
│
├── data/
│   ├── raw/
│   │   └── OSM_four_arc_merged_V3.csv
│   └── processed/
│
├── docs/
│   └── daily_progress.md
│
├── notebooks/
│
├── reports/
│   ├── category_summary.csv
│   ├── geographic_summary.csv
│   ├── location_hotspots.csv
│   ├── mumbai_venue_density.png
│   └── top_10_categories.png
│
├── src/
│   ├── analyze_data.py
│   ├── geographic_analysis.py
│   ├── inspect_data.py
│   └── visualize_categories.py
│
├── static/
│   └── style.css
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── analytics.html
│   ├── locations.html
│   └── venues.html
│
├── app.py
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sailajasanga801-sketch/-GeoPulse-Hyper-Local-Retail-Mobility-Analytics.git
```

### 2. Navigate to the Project Directory

```bash
cd GeoPulse_Hyper_Local_Retail_Mobility_Analytics
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install flask pandas
```

### 5. Run the Application

```bash
python app.py
```

Open the local Flask URL displayed in the terminal. Usually:

```text
http://127