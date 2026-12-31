import pandas as pd
import streamlit as st


@st.cache_data
def load_and_clean_data(filepath: str = "data/train.csv") -> pd.DataFrame:
    df = pd.read_csv(filepath)

    # 1. Remove duplicates if any
    df = df.drop_duplicates().copy()

    # 2. Parse dates (DD/MM/YYYY format)
    df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True, errors="coerce")
    df["Ship Date"] = pd.to_datetime(df["Ship Date"], dayfirst=True, errors="coerce")

    # 3. Handle missing Postal Codes (all 11 missing rows are Burlington, Vermont -> 05401)
    df["Postal Code"] = df["Postal Code"].fillna(5401).astype(int).astype(str)

    # 4. Trim whitespace in text columns
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    # 5. Feature engineering for richer EDA & numerical correlations
    df["Shipping Days"] = (df["Ship Date"] - df["Order Date"]).dt.days
    df["Order Year"] = df["Order Date"].dt.year
    df["Order Month"] = df["Order Date"].dt.month
    df["Order Quarter"] = df["Order Date"].dt.quarter
    df["Year-Month"] = df["Order Date"].dt.to_period("M").astype(str)

    return df


def apply_sidebar_filters(df: pd.DataFrame) -> pd.DataFrame:
    st.sidebar.header("Dashboard Filters")

    min_date = df["Order Date"].min().date()
    max_date = df["Order Date"].max().date()
    min_sales = float(df["Sales"].min())
    max_sales = float(df["Sales"].max())

    categories = ["All"] + sorted(df["Category"].unique().tolist())
    regions = sorted(df["Region"].unique().tolist())

    # Initialize session state for reset button
    defaults = {
        "date_range": (min_date, max_date),
        "category": "All",
        "sales_range": (min_sales, max_sales),
        "regions": regions,
        "search_text": "",
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val

    # 6. Reset / Clear Filters Button
    if st.sidebar.button("Reset / Clear Filters", use_container_width=True):
        for key, val in defaults.items():
            st.session_state[key] = val
        st.rerun()

    # 1. Date / Time Range Filter
    selected_dates = st.sidebar.date_input(
        "1. Order Date Range",
        min_value=min_date,
        max_value=max_date,
        key="date_range",
    )

    # 2. Category Dropdown Filter
    selected_category = st.sidebar.selectbox(
        "2. Product Category",
        options=categories,
        key="category",
    )

    # 3. Numerical Range Slider
    selected_sales = st.sidebar.slider(
        "3. Sales Amount Range ($)",
        min_value=min_sales,
        max_value=max_sales,
        key="sales_range",
    )

    # 4. Multi-Select Filter
    selected_regions = st.sidebar.multiselect(
        "4. Region (Multi-Select)",
        options=regions,
        key="regions",
    )

    # 5. Search / Text Filter
    search_query = st.sidebar.text_input(
        "5. Search Product / Customer / City",
        placeholder="e.g. Chair, Lahore, Claire...",
        key="search_text",
    )

    # Apply all filters to a copy of df
    filtered_df = df.copy()

    if isinstance(selected_dates, (list, tuple)) and len(selected_dates) == 2:
        start_d, end_d = pd.to_datetime(selected_dates[0]), pd.to_datetime(selected_dates[1])
        filtered_df = filtered_df[
            (filtered_df["Order Date"] >= start_d) & (filtered_df["Order Date"] <= end_d)
        ]

    if selected_category != "All":
        filtered_df = filtered_df[filtered_df["Category"] == selected_category]

    filtered_df = filtered_df[
        (filtered_df["Sales"] >= selected_sales[0]) & (filtered_df["Sales"] <= selected_sales[1])
    ]

    if selected_regions:
        filtered_df = filtered_df[filtered_df["Region"].isin(selected_regions)]
    else:
        filtered_df = filtered_df.iloc[0:0]

    if search_query.strip():
        q = search_query.strip()
        mask = (
            filtered_df["Product Name"].str.contains(q, case=False, na=False)
            | filtered_df["Customer Name"].str.contains(q, case=False, na=False)
            | filtered_df["City"].str.contains(q, case=False, na=False)
            | filtered_df["Sub-Category"].str.contains(q, case=False, na=False)
        )
        filtered_df = filtered_df[mask]

    return filtered_df

