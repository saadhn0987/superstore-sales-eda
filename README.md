# Superstore Sales — Interactive EDA Dashboard

An interactive data visualization dashboard built with Python, Pandas, Matplotlib, Seaborn, and Streamlit for the Exploratory Data Analysis (EDA) course project.

## Dataset
- **Name:** Superstore Sales Dataset (`train.csv`)
- **Size:** 9,800 rows × 18 columns (2015–2018)
- **Source:** Kaggle (`https://www.kaggle.com/datasets/rohitsahoo/sales-forecasting`)
- **License:** Open-source dataset for educational use (verify license on the Kaggle dataset page)

## Data Cleaning Summary
- Removed duplicates (if any) and trimmed whitespace in text columns.
- Converted `Order Date` and `Ship Date` to datetime (`DD/MM/YYYY`).
- Filled 11 missing `Postal Code` values (all Burlington, Vermont) with `05401`.
- Engineered `Shipping Days`, `Order Year`, `Order Month`, `Order Quarter`, and `Year-Month`.

## Installation & How to Run
1. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
