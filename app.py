
from flask import Flask, render_template, request, Response
from pathlib import Path
import pandas as pd
import json
import io
import math

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "raw" / "OSM_four_arc_merged_V3.csv"

PER_PAGE = 25
MAP_LIMIT = 2500

REQUIRED_COLUMNS = [
    "Venue",
    "Category",
    "Venue Latitude",
    "Venue Longitude"
]

SORT_OPTIONS = {
    "venue": "Venue",
    "category": "Category_Clean",
    "latitude": "Venue Latitude",
    "longitude": "Venue Longitude"
}


# ==========================================
# LOAD DATASET
# ==========================================

def load_data():

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_csv(DATA_PATH)

    missing_columns = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing dataset columns: {missing_columns}"
        )

    df["Venue"] = (
        df["Venue"]
        .fillna("")
        .astype(str)
        .str.strip()
    )

    df["Category_Clean"] = (
        df["Category"]
        .fillna("Uncategorized")
        .astype(str)
        .str.strip()
        .str.casefold()
    )

    df.loc[
        df["Category_Clean"] == "",
        "Category_Clean"
    ] = "uncategorized"

    df["Venue Latitude"] = pd.to_numeric(
        df["Venue Latitude"],
        errors="coerce"
    )

    df["Venue Longitude"] = pd.to_numeric(
        df["Venue Longitude"],
        errors="coerce"
    )

    return df


# ==========================================
# COMMON FILTER FUNCTION
# ==========================================

def get_filtered_data(df):

    category = request.args.get(
        "category", "all"
    ).strip().casefold()

    search_query = request.args.get(
        "q", ""
    ).strip()

    valid_categories = set(
        df["Category_Clean"].unique()
    )

    if category != "all" and category not in valid_categories:
        category = "all"

    filtered = df[
        df["Venue"] != ""
    ].copy()

    if category != "all":
        filtered = filtered[
            filtered["Category_Clean"] == category
        ]

    if search_query:
        mask = (
            filtered["Venue"].str.contains(
                search_query,
                case=False,
                na=False,
                regex=False
            )
            |
            filtered["Category_Clean"].str.contains(
                search_query,
                case=False,
                na=False,
                regex=False
            )
        )

        filtered = filtered[mask]

    return filtered, category, search_query


# ==========================================
# VALID COORDINATES
# ==========================================

def get_valid_coordinates(df):

    return df[
        df["Venue Latitude"].between(-90, 90)
        &
        df["Venue Longitude"].between(-180, 180)
    ].dropna(
        subset=[
            "Venue Latitude",
            "Venue Longitude"
        ]
    )


# ==========================================
# COMMON PAGE DATA
# ==========================================

def get_common_data(df):

    category_counts = (
        df["Category_Clean"]
        .value_counts()
    )

    total_venues = len(df)

    top_category = (
        category_counts.index[0].title()
        if not category_counts.empty
        else "N/A"
    )

    least_category = (
        category_counts.index[-1].title()
        if not category_counts.empty
        else "N/A"
    )

    mapped_df = get_valid_coordinates(df)

    return {
        "total_venues": total_venues,
        "total_categories": int(
            df["Category_Clean"].nunique()
        ),
        "top_category": top_category,
        "least_category": least_category,
        "total_mapped": len(mapped_df)
    }


# ==========================================
# PAGINATION FUNCTION
# ==========================================

def get_pagination(df):

    total_records = len(df)

    try:
        page = max(
            1,
            int(request.args.get("page", 1))
        )
    except (ValueError, TypeError):
        page = 1

    total_pages = max(
        1,
        math.ceil(total_records / PER_PAGE)
    )

    page = min(page, total_pages)

    start = (page - 1) * PER_PAGE

    page_df = df.iloc[
        start:start + PER_PAGE
    ]

    return page_df, page, total_pages


# ==========================================
# MAP DATA FUNCTION
# ==========================================

def get_map_data(df):

    mapped_df = get_valid_coordinates(df)

    total_mapped = len(mapped_df)

    is_sampled = total_mapped > MAP_LIMIT

    if is_sampled:
        map_df = mapped_df.sample(
            n=MAP_LIMIT,
            random_state=42
        )
    else:
        map_df = mapped_df

    map_points = []

    for _, row in map_df.iterrows():

        map_points.append({
            "venue": str(row["Venue"]),
            "category": str(
                row["Category_Clean"]
            ).title(),
            "lat": float(
                row["Venue Latitude"]
            ),
            "lon": float(
                row["Venue Longitude"]
            )
        })

    return map_points, total_mapped, is_sampled


# ==========================================
# SIDEBAR CATEGORY OPTIONS
# ==========================================

def get_categories(df):

    return sorted(
        df["Category_Clean"].unique()
    )


# ==========================================
# 1. OVERVIEW PAGE
# ==========================================

@app.route("/")
def home():

    df = load_data()

    common = get_common_data(df)

    category_counts = (
        df["Category_Clean"]
        .value_counts()
        .head(5)
    )

    overview_categories = [
        {
            "name": name.title(),
            "count": int(count),
            "percentage": round(
                count / len(df) * 100, 2
            ) if len(df) else 0
        }
        for name, count in category_counts.items()
    ]

    return render_template(
        "index.html",
        active_page="overview",
        common=common,
        overview_categories=overview_categories
    )


# ==========================================
# 2. CATEGORY ANALYTICS PAGE
# ==========================================

@app.route("/analytics")
def analytics():

    df = load_data()

    common = get_common_data(df)

    category_counts = (
        df["Category_Clean"]
        .value_counts()
    )

    category_stats = []

    for name, count in category_counts.items():

        percentage = (
            count / len(df) * 100
            if len(df)
            else 0
        )

        category_stats.append({
            "name": name.title(),
            "count": int(count),
            "percentage": round(
                percentage, 2
            )
        })

    top_categories = category_counts.head(10)

    chart_labels = [
        name.title()
        for name in top_categories.index
    ]

    chart_values = [
        int(value)
        for value in top_categories.values
    ]

    return render_template(
        "analytics.html",
        active_page="analytics",
        common=common,
        category_stats=category_stats,
        chart_labels=chart_labels,
        chart_values=chart_values
    )


# ==========================================
# 3. LOCATION INSIGHTS PAGE
# ==========================================

@app.route("/locations")
def locations():

    df = load_data()

    common = get_common_data(df)

    filtered_df, selected_category, search_query = (
        get_filtered_data(df)
    )

    map_points, total_mapped, is_sampled = (
        get_map_data(filtered_df)
    )

    mapped_df = get_valid_coordinates(
        filtered_df
    )

    if not mapped_df.empty:

        geo_insights = {
            "min_lat": round(
                mapped_df["Venue Latitude"].min(), 5
            ),
            "max_lat": round(
                mapped_df["Venue Latitude"].max(), 5
            ),
            "min_lon": round(
                mapped_df["Venue Longitude"].min(), 5
            ),
            "max_lon": round(
                mapped_df["Venue Longitude"].max(), 5
            )
        }

    else:

        geo_insights = {
            "min_lat": "N/A",
            "max_lat": "N/A",
            "min_lon": "N/A",
            "max_lon": "N/A"
        }

    return render_template(
        "locations.html",
        active_page="locations",
        common=common,
        map_points=map_points,
        total_mapped=total_mapped,
        is_sampled=is_sampled,
        geo_insights=geo_insights,
        categories=get_categories(df),
        selected_category=selected_category,
        search_query=search_query,
        filtered_count=len(filtered_df)
    )


# ==========================================
# 4. VENUE EXPLORER PAGE
# ==========================================

@app.route("/venues")
def venues():

    df = load_data()

    common = get_common_data(df)

    filtered_df, selected_category, search_query = (
        get_filtered_data(df)
    )

    sort_by = request.args.get(
        "sort", "venue"
    )

    sort_order = request.args.get(
        "order", "asc"
    )

    if sort_by not in SORT_OPTIONS:
        sort_by = "venue"

    if sort_order not in ["asc", "desc"]:
        sort_order = "asc"

    sort_column = SORT_OPTIONS[sort_by]

    filtered_df = filtered_df.sort_values(
        by=sort_column,
        ascending=(sort_order == "asc"),
        na_position="last"
    )

    total_filtered = len(filtered_df)

    page_df, page, total_pages = (
        get_pagination(filtered_df)
    )

    venue_records = []

    for _, row in page_df.iterrows():

        latitude = row["Venue Latitude"]
        longitude = row["Venue Longitude"]

        venue_records.append({
            "venue": row["Venue"],
            "category": row["Category_Clean"].title(),
            "latitude": (
                round(float(latitude), 5)
                if pd.notna(latitude)
                else None
            ),
            "longitude": (
                round(float(longitude), 5)
                if pd.notna(longitude)
                else None
            )
        })

    return render_template(
        "venues.html",
        active_page="venues",
        common=common,
        venue_records=venue_records,
        categories=get_categories(df),
        selected_category=selected_category,
        search_query=search_query,
        total_filtered=total_filtered,
        page=page,
        total_pages=total_pages,
        per_page=PER_PAGE,
        sort_by=sort_by,
        sort_order=sort_order
    )


# ==========================================
# 5. DOWNLOAD FILTERED CSV
# ==========================================

@app.route("/download-csv")
def download_csv():

    df = load_data()

    filtered_df, selected_category, search_query = (
        get_filtered_data(df)
    )

    output = io.StringIO()

    filtered_df.to_csv(
        output,
        index=False
    )

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
                "attachment; filename=geopulse_venues.csv"
        }
    )


# ==========================================
# ERROR HANDLERS
# ==========================================

@app.errorhandler(FileNotFoundError)
def handle_missing_file(error):

    return (
        "Dataset not found. Check the CSV file inside data/raw.",
        500
    )


@app.errorhandler(ValueError)
def handle_data_error(error):

    return str(error), 500


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app.run(debug=True)
