# Netflix Titles Exploratory Data Analysis Dashboard

An interactive data visualization dashboard built with Python, Pandas, Matplotlib, Seaborn, and Streamlit for analyzing the Netflix catalog.

## Dataset
- **File:** `netflix_titles.csv`
- **Size:** 8,807 rows × 12 columns
- **Types:** 6,131 Movies and 2,676 TV Shows
- **Release Year Range:** 1925 to 2021

## Data Cleaning Summary
- Filled missing values in `director`, `cast`, and `country` with `"Unknown"`.
- Filled missing values in `rating` with `"Not Rated"`.
- Converted `date_added` to datetime format and extracted `year_added`.
- Extracted `primary_country` and numeric `duration_value` for charts.

## Installation & How to Run
1. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
