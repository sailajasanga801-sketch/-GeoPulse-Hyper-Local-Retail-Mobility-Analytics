# GeoPulse – Hyper-Local Retail Mobility Analytics

GeoPulse is a Flask-based analytics dashboard for exploring Points of Interest (POI) and retail venue distribution across Mumbai. It helps users understand venue categories, explore geographic locations, and inspect individual venue records through interactive visualizations and filters.

> **Data scope:** This project analyzes venue and POI records. It does not contain actual customer movement, live mobility, or footfall measurements.

## Project Overview

The project uses Mumbai venue data collected from OpenStreetMap-related sources. It combines category analysis, geographic exploration, and venue-level search in a web-based dashboard.

### Key Features

- **Overview Dashboard:** Displays important dataset statistics and venue summaries.
- **Category Analytics:** Explores venue category distribution and highlights major categories.
- **Location Insights:** Displays geographic information using venue latitude and longitude.
- **Venue Explorer:** Allows users to search and inspect venue names, categories, and coordinates.
- **Interactive Filtering:** Supports category-based filtering and venue/category search.
- **Geographic Visualization:** Uses valid coordinates to explore the spatial distribution of venues.
- **CSV Export:** Allows filtered venue data to be downloaded for further analysis.

## Dataset Information

**Dataset:** `OSM_four_arc_merged_V3.csv`

**Location:** `data/raw/OSM_four_arc_merged_V3.csv`

The inspected dataset contains:

- 25,477 records
- 9 original columns
- 18,450 unique venue names
- 675 original category labels
- 654 normalized category labels
- 24,353 records with valid geographic coordinates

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

The dataset also contains an `Unnamed: 0` column.

*Dataset statistics are based on the inspected source dataset and may change if the dataset is updated.*

## Technology Stack

- **Programming Language:** Python
- **Web Framework:** Flask
- **Data Processing:** Pandas
- **Frontend:** HTML, CSS, JavaScript
- **Charts:** Chart.js
- **Maps:** Leaflet.js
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

### 2. Open the Project Directory

```bash
cd GeoPulse_Hyper_Local_Retail_Mobility_Analytics
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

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

Open the local Flask URL displayed in the terminal, usually:

```text
http://127.0.0.1:5000/
```

## Data and Analysis Workflow

1. Load the raw Mumbai POI dataset.
2. Inspect and clean venue names and category values.
3. Validate latitude and longitude coordinates.
4. Analyze venue category distribution.
5. Generate geographic summaries and visualizations.
6. Explore the processed information through the Flask dashboard.

## Project Limitations

- The dataset represents venue records, not real-time customer activity.
- Customer footfall and movement patterns cannot be measured from the available data.
- The source dataset does not contain a dedicated locality or neighborhood column.
- Geographic analysis depends on the availability and validity of latitude and longitude values.

## Future Improvements

- Add an interactive venue density heatmap.
- Introduce category comparison insights.
- Develop a nearby venue finder using geographic coordinates.
- Improve venue search and filtering.
- Add downloadable analytical PDF reports.
- Enhance dashboard navigation and user experience.

## Author

**Sailaja Sanga**

Project: GeoPulse – Hyper-Local Retail Mobility Analytics