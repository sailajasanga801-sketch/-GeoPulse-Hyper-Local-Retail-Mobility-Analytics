# GeoPulse – Hyper-Local Retail Mobility Analytics

## Project Overview

GeoPulse is a web-based analytics application designed to explore Points of Interest (POI) and venue distribution across Mumbai.

The project analyzes venue categories and geographic coordinates to provide insights through an interactive dashboard.

## Project Objectives

- Analyze the distribution of venues across Mumbai.
- Understand category-wise venue patterns.
- Explore geographic information using latitude and longitude.
- Present useful insights through interactive visualizations.
- Provide category-based filtering for easier data exploration.

## Dataset Information

The project uses a Mumbai Points of Interest (POI) dataset.

| Dataset Detail | Information |
|---|---|
| Total Records | 25,477 |
| Columns | 9 |
| Unique Venues | 18,450 |
| Original Categories | 675 |
| Cleaned Categories | 654 |
| Leading Category | Retail |
| Retail Records | 1,579 |

Important attributes include:
- Venue
- Category
- Venue Latitude
- Venue Longitude

## Key Features

### 1. Interactive Analytics Dashboard
Displays important dataset statistics through summary cards.

### 2. Category Distribution Analysis
Visualizes the top 10 venue categories using a horizontal bar chart.

### 3. Category-Based Filtering
Allows users to select a category and explore matching venue records.

### 4. Venue Details Table
Displays venue names, category labels, latitude, and longitude.

### 5. Data Presentation Improvements
Filters blank venue names from the displayed venue table.

### 6. Responsive User Interface
Provides a structured dashboard layout using HTML and CSS.

## Technologies Used

- Python
- Flask
- Pandas
- HTML
- CSS
- JavaScript
- Chart.js
- Git and GitHub

## Project Structure

```text
GeoPulse_Hyper_Local_Retail_Mobility_Analytics/
│
├── app.py
├── README.md
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── reports/
├── src/
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/sailajasanga801-sketch/-GeoPulse-Hyper-Local-Retail-Mobility-Analytics.git
```

### 2. Navigate to the project folder

```bash
cd -GeoPulse-Hyper-Local-Retail-Mobility-Analytics
```

### 3. Install dependencies

```bash
pip install flask pandas
```

### 4. Add the dataset

Place the required dataset at:

```text
data/raw/OSM_four_arc_merged_V3.csv
```

### 5. Run the application

```bash
python app.py
```

### 6. Open the dashboard

```text
http://127.0.0.1:5000
```

## Current Project Status

The GeoPulse Flask dashboard includes:
- Dataset summary metrics
- Top 10 category visualization
- Interactive category filtering
- Venue details table
- Blank venue-name filtering
- Styled dashboard interface

## Project Scope

GeoPulse focuses on POI and venue distribution analysis. The dataset represents venue listings and geographic locations; it does not directly measure actual customer footfall or movement.

## Repository

GitHub: https://github.com/sailajasanga801-sketch/-GeoPulse-Hyper-Local-Retail-Mobility-Analytics
