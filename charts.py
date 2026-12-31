import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Consistent global color theme
PRIMARY_PALETTE = ["#1f4e79", "#2e75b6", "#5b9bd5", "#f4b183", "#c55a11", "#70ad47"]
sns.set_theme(style="whitegrid", palette=PRIMARY_PALETTE)


def _empty_fig(title: str):
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.text(0.5, 0.5, "No data for selected filters", ha="center", va="center", fontsize=12)
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.axis("off")
    return fig


def plot_pie_segment(df: pd.DataFrame):
    title = "Sales Share by Customer Segment"
    if df.empty:
        return _empty_fig(title)
    fig, ax = plt.subplots(figsize=(6, 4))
    seg_sales = df.groupby("Segment")["Sales"].sum()
    ax.pie(
        seg_sales,
        labels=seg_sales.index,
        autopct="%1.1f%%",
        startangle=140,
        colors=PRIMARY_PALETTE[: len(seg_sales)],
        wedgeprops={"edgecolor": "white"},
    )
    ax.set_title(title, fontsize=13, fontweight="bold")
    return fig


def plot_histogram_sales(df: pd.DataFrame):
    title = "Distribution of Sales (Up to 95th Percentile)"
    if df.empty:
        return _empty_fig(title)
    fig, ax = plt.subplots(figsize=(6, 4))
    cap = df["Sales"].quantile(0.95)
    subset = df[df["Sales"] <= cap]["Sales"]
    sns.histplot(subset, bins=30, kde=True, color="#2e75b6", ax=ax)
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_xlabel("Sales ($)")
    ax.set_ylabel("Order Frequency")
    return fig


def plot_line_monthly_sales(df: pd.DataFrame):
    title = "Monthly Sales Trend Over Time"
    if df.empty:
        return _empty_fig(title)
    fig, ax = plt.subplots(figsize=(10, 4))
    monthly = df.groupby("Year-Month")["Sales"].sum().reset_index().sort_values("Year-Month")
    ax.plot(monthly["Year-Month"], monthly["Sales"], marker="o", color="#1f4e79", linewidth=2, label="Monthly Sales")
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_xlabel("Year-Month")
    ax.set_ylabel("Total Sales ($)")
    step = max(1, len(monthly) // 10)
    ax.set_xticks(range(0, len(monthly), step))
    ax.set_xticklabels(monthly["Year-Month"].iloc[::step], rotation=45, ha="right")
    ax.legend()
    plt.tight_layout()
    return fig


def plot_bar_subcategory(df: pd.DataFrame):
    title = "Top 10 Sub-Categories by Total Sales"
    if df.empty:
        return _empty_fig(title)
    fig, ax = plt.subplots(figsize=(6, 4))
    top_sub = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False).head(10).reset_index()
    sns.barplot(data=top_sub, y="Sub-Category", x="Sales", color="#2e75b6", ax=ax)
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_xlabel("Total Sales ($)")
    ax.set_ylabel("Sub-Category")
    plt.tight_layout()
    return fig


def plot_scatter_shipping_sales(df: pd.DataFrame):
    title = "Shipping Days vs. Sales by Category"
    if df.empty:
        return _empty_fig(title)
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.scatterplot(data=df, x="Shipping Days", y="Sales", hue="Category", alpha=0.6, ax=ax)
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_xlabel("Shipping Days (Ship Date - Order Date)")
    ax.set_ylabel("Sales ($)")
    ax.legend(title="Category")
    plt.tight_layout()
    return fig


def plot_box_sales_region(df: pd.DataFrame):
    title = "Sales Spread & Outliers by Region (Log Scale)"
    if df.empty:
        return _empty_fig(title)
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.boxplot(data=df, x="Region", y="Sales", hue="Region", legend=False, ax=ax)
    ax.set_yscale("log")
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_xlabel("Region")
    ax.set_ylabel("Sales ($) [Log Scale]")
    plt.tight_layout()
    return fig


def plot_heatmap_correlation(df: pd.DataFrame):
    title = "Feature Correlation Heatmap"
    if df.empty or len(df) < 2:
        return _empty_fig(title)
    fig, ax = plt.subplots(figsize=(6, 4))
    num_cols = ["Sales", "Shipping Days", "Order Year", "Order Month", "Order Quarter"]
    corr = df[num_cols].corr()
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="Blues", vmin=-1, vmax=1, ax=ax)
    ax.set_title(title, fontsize=13, fontweight="bold")
    plt.tight_layout()
    return fig


def plot_area_cumulative_sales(df: pd.DataFrame):
    title = "Cumulative Sales Over Time"
    if df.empty:
        return _empty_fig(title)
    fig, ax = plt.subplots(figsize=(10, 4))
    monthly = df.groupby("Year-Month")["Sales"].sum().reset_index().sort_values("Year-Month")
    monthly["Cumulative Sales"] = monthly["Sales"].cumsum()
    ax.fill_between(range(len(monthly)), monthly["Cumulative Sales"], color="#5b9bd5", alpha=0.45, label="Cumulative Sales")
    ax.plot(range(len(monthly)), monthly["Cumulative Sales"], color="#1f4e79", linewidth=2)
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_xlabel("Year-Month")
    ax.set_ylabel("Cumulative Sales ($)")
    step = max(1, len(monthly) // 10)
    ax.set_xticks(range(0, len(monthly), step))
    ax.set_xticklabels(monthly["Year-Month"].iloc[::step], rotation=45, ha="right")
    ax.legend()
    plt.tight_layout()
    return fig


def plot_count_ship_mode(df: pd.DataFrame):
    title = "Order Frequency by Ship Mode"
    if df.empty:
        return _empty_fig(title)
    fig, ax = plt.subplots(figsize=(6, 4))
    order = df["Ship Mode"].value_counts().index
    sns.countplot(data=df, x="Ship Mode", order=order, hue="Ship Mode", legend=False, ax=ax)
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_xlabel("Ship Mode")
    ax.set_ylabel("Number of Orders")
    plt.xticks(rotation=15)
    plt.tight_layout()
    return fig


def plot_violin_shipping_category(df: pd.DataFrame):
    title = "Shipping Days Density by Category"
    if df.empty:
        return _empty_fig(title)
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.violinplot(data=df, x="Category", y="Shipping Days", hue="Category", legend=False, ax=ax)
    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_xlabel("Category")
    ax.set_ylabel("Shipping Days")
    plt.tight_layout()
    return fig
