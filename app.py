import streamlit as st
from filters import load_and_clean_data, apply_sidebar_filters
import charts

st.set_page_config(
    page_title="Superstore Sales EDA Dashboard",
    page_icon="📊",
    layout="wide",
)

# Header
st.title("Superstore Sales EDA Dashboard")
st.markdown(
    "This dashboard analyzes sales, shipping days, and regional performance from the Superstore dataset (2015-2018). "
    "Use the sidebar filters to explore the data.")

# Load, clean, and filter data
df = load_and_clean_data("data/train.csv")
filtered_df = apply_sidebar_filters(df)

# KPI Cards
st.subheader("Key Performance Indicators")
k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total Records", f"{len(filtered_df):,}")
k2.metric("Total Sales", f"${filtered_df['Sales'].sum()/1e6:.2f}M" if not filtered_df.empty else "$0.00")
k3.metric("Average Sale", f"${filtered_df['Sales'].mean():,.2f}" if not filtered_df.empty else "$0.00")
k4.metric("Highest Sale", f"${filtered_df['Sales'].max():,.2f}" if not filtered_df.empty else "$0.00")
k5.metric(
    "Avg Shipping Days",
    f"{filtered_df['Shipping Days'].mean():.2f}" if not filtered_df.empty else "0.00",
)

st.divider()

# Section 1: Time Trends
st.subheader("Sales Trends Over Time")
st.pyplot(charts.plot_line_monthly_sales(filtered_df))
st.pyplot(charts.plot_area_cumulative_sales(filtered_df))

# Section 2: Category & Regional Breakdown
st.subheader("Category, Segment & Shipping Overview")
c1, c2 = st.columns(2)
with c1:
    st.pyplot(charts.plot_pie_segment(filtered_df))
    st.pyplot(charts.plot_bar_subcategory(filtered_df))
with c2:
    st.pyplot(charts.plot_count_ship_mode(filtered_df))
    st.pyplot(charts.plot_box_sales_region(filtered_df))

# Section 3: Distributions & Relationships
st.subheader("Distributions, Density & Correlations")
c3, c4 = st.columns(2)
with c3:
    st.pyplot(charts.plot_histogram_sales(filtered_df))
    st.pyplot(charts.plot_scatter_shipping_sales(filtered_df))
with c4:
    st.pyplot(charts.plot_violin_shipping_category(filtered_df))
    st.pyplot(charts.plot_heatmap_correlation(filtered_df))

# Data Preview
with st.expander("View Filtered Raw Data"):
    st.dataframe(filtered_df.head(100), use_container_width=True)
