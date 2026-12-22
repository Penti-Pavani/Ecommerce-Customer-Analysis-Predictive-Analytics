import os
import subprocess
import sys
import streamlit as st
import pandas as pd
import sqlite3
import sys
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(

    page_title="E-commerce Intelligence Dashboard",
    page_icon="🛒",
    layout="wide"
)

# ==========================================
# MODERN BLUE & WHITE DASHBOARD THEME
# ==========================================

st.markdown("""
<style>

/* Overall page */
.stApp {
    background: #F5F7FA;
    color: #334155;
    font-family: "Segoe UI", sans-serif;
}

/* Main content area */
.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Main title */
h1 {
    color: #17365D !important;
    font-size: 30px !important;
    font-weight: 750 !important;
    letter-spacing: -0.6px;
}

/* Section headings */
h2 {
    color: #17365D !important;
    font-size: 23px !important;
    font-weight: 700 !important;
}

h3 {
    color: #24476B !important;
    font-size: 18px !important;
    font-weight: 650 !important;
}


/* =================================
   MODERN SIDEBAR NAVIGATION
================================= */

/* White sidebar background */
[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E5EAF0;
}

/* Default sidebar text */
[data-testid="stSidebar"] * {
    color: #334155;
}

/* Sidebar title */
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #17365D !important;
    font-weight: 700;
}

/* Navigation link container */
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] a {
    display: block;
    color: #475569 !important;
    background-color: transparent;
    text-decoration: none !important;
    padding: 10px 12px;
    margin: 3px 0;
    border-radius: 7px;
    font-size: 14px;
    font-weight: 500;
    transition: background-color 0.2s ease;
}

/* Navigation hover effect */
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] a:hover {
    color: #1D4ED8 !important;
    background-color: #EFF6FF;
}

/* Sidebar filter labels */
[data-testid="stSidebar"] label {
    color: #334155 !important;
    font-weight: 600;
}

/* Sidebar filter headings */
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #475569;
}

/* Sidebar select boxes */
[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #F8FAFC;
    border-color: #DCE4ED;
    border-radius: 7px;
}



/* Professional KPI cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 22px 20px;
    border: 1px solid #E2E8F0;
    border-top: 4px solid #2563EB;
    border-radius: 12px;
    box-shadow: 0 3px 10px rgba(15, 23, 42, 0.04);
    min-height: 115px;
}

/* KPI labels */
[data-testid="stMetricLabel"] {
    color: #64748B !important;
    font-size: 13px;
    font-weight: 600;
}

/* KPI values */
[data-testid="stMetricValue"] {
    color: #17365D !important;
    font-size: 25px;
    font-weight: 750;
}

/* Buttons */
.stButton > button {
    background: #2563EB;
    color: white;
    border: 1px solid #2563EB;
    border-radius: 8px;
    padding: 9px 18px;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: #1D4ED8;
    border-color: #1D4ED8;
    color: white;
}

/* Input boxes */
.stTextInput input,
.stNumberInput input {
    background: #FFFFFF;
    border: 1px solid #D6DEE8;
    border-radius: 8px;
}

/* Data tables */
[data-testid="stDataFrame"] {
    background: #FFFFFF;
    border: 1px solid #E5EAF0;
    border-radius: 10px;
    padding: 5px;
}

/* Chart containers */
[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border: 1px solid #E5EAF0;
    border-radius: 12px;
    padding: 10px;
    box-shadow: 0 2px 8px rgba(23, 54, 93, 0.04);
}

/* Horizontal separators */
hr {
    border-color: #E2E8F0;
}

/* Success and information messages */
[data-testid="stAlert"] {
    border-radius: 9px;
}

</style>
""", unsafe_allow_html=True)


st.title("🛒 E-commerce Customer Analysis & Predictive Analytics")

st.subheader(
    "An Interactive Business Intelligence and Machine Learning Platform"
)

st.markdown("""
This platform analyzes historical e-commerce transactions to understand
customer behaviour, identify customer segments, predict customer churn,
analyze product performance, and generate product recommendations.
""")

st.divider()
# Sidebar Navigation

# ==========================================
# PROFESSIONAL SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("🛒 E-commerce Analytics")
st.sidebar.caption("Business Intelligence Platform")

st.sidebar.markdown("---")

st.sidebar.markdown("**BUSINESS OVERVIEW**")
st.sidebar.markdown("""
- [Business Overview](#business-performance-overview)
- [Monthly Sales](#interactive-monthly-sales-trend)
- [Country Sales](#country-wise-sales-analysis)
""")

st.sidebar.markdown("**CUSTOMER ANALYTICS**")
st.sidebar.markdown("""
- [Customer SQL Analysis](#top-10-customers-by-revenue-sql)
- [Country SQL Analysis](#country-wise-revenue-sql)
- [Business Metrics](#additional-business-metrics)
- [Customer Segmentation](#customer-segmentation-analysis)
""")

st.sidebar.markdown("**PRODUCT ANALYTICS**")
st.sidebar.markdown("""
- [Product Performance](#product-performance-analysis)
- [Product Recommendations](#product-recommendation-system)
""")

st.sidebar.markdown("**PREDICTIONS & REPORTS**")
st.sidebar.markdown("""
- [Churn Prediction](#customer-churn-prediction)
- [Sales Forecasting](#sales-forecasting-analysis)
- [Download Reports](#download-filtered-reports)
""")

st.sidebar.markdown("---")




@st.cache_data
def load_data():

    database_path = "database/ecommerce.db"

    # Check whether the transactions table exists
    database_ready = False

    if os.path.exists(database_path):
        connection = sqlite3.connect(database_path)

        cursor = connection.cursor()
        cursor.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type='table'
            AND name='transactions'
        """)

        database_ready = cursor.fetchone() is not None
        connection.close()

    # Create database if file or table is missing
    if not database_ready:

        st.info("Preparing database. Please wait...")

        subprocess.run(
            [sys.executable, "database/create_database.py"],
            check=True
        )

    # Load transactions
    connection = sqlite3.connect(database_path)

    data = pd.read_sql_query(
        "SELECT * FROM transactions",
        connection
    )

    connection.close()

    data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"])
    data["Revenue"] = data["Quantity"] * data["UnitPrice"]

    return data




data = load_data()

print("Data loaded successfully from SQLite!")
print("Total records:", len(data))

# Dashboard filters
st.sidebar.header("Dashboard Filters")

countries = ["All Countries"] + sorted(
    data["Country"].dropna().unique().tolist()
)

selected_country = st.sidebar.selectbox(
    "Select Country",
    countries
)

min_date = data["InvoiceDate"].min().date()
max_date = data["InvoiceDate"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Apply filters
filtered_data = data.copy()

if selected_country != "All Countries":
    filtered_data = filtered_data[
        filtered_data["Country"] == selected_country
    ]

if len(selected_dates) == 2:
    start_date, end_date = selected_dates

    filtered_data = filtered_data[
        (filtered_data["InvoiceDate"].dt.date >= start_date) &
        (filtered_data["InvoiceDate"].dt.date <= end_date)
    ]

# Dataset preview
st.success("Dataset loaded successfully!")

st.subheader("Filtered Dataset Preview")
st.dataframe(filtered_data.head(10), width="stretch")

# Business Performance KPIs
st.subheader("Business Performance Overview")

total_transactions = filtered_data["InvoiceNo"].nunique()
total_products = filtered_data["StockCode"].nunique()
total_customers = filtered_data["CustomerID"].nunique()
total_revenue = filtered_data["Revenue"].sum()


# ==========================================
# PROFESSIONAL BUSINESS KPI CARDS
# ==========================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="🧾 Total Transactions",
        value=f"{total_transactions:,}"
    )

with col2:
    st.metric(
        label="📦 Total Products",
        value=f"{total_products:,}"
    )

with col3:
    st.metric(
        label="👥 Total Customers",
        value=f"{total_customers:,}"
    )

with col4:
    st.metric(
        label="💰 Total Revenue",
        value=f"£{total_revenue:,.2f}"
    )


# Interactive Monthly Sales Trend
st.subheader("Interactive Monthly Sales Trend")

monthly_sales = (
    filtered_data
    .groupby(filtered_data["InvoiceDate"].dt.to_period("M"))["Revenue"]
    .sum()
    .reset_index()
)

monthly_sales["InvoiceDate"] = monthly_sales["InvoiceDate"].astype(str)

fig = px.line(
    monthly_sales,
    x="InvoiceDate",
    y="Revenue",
    title="Monthly Revenue Trend",
    markers=True,
    color_discrete_sequence=["#2563EB"],
    labels={
        "InvoiceDate": "Month",
        "Revenue": "Revenue (£)"
    }
)

fig.update_traces(
    line=dict(width=3),
    marker=dict(size=8)
)

fig.update_layout(
    template="plotly_white",
    hovermode="x unified",
    title_font_size=20,
    title_font_color="#17365D"
)

st.plotly_chart(fig, width="stretch")

# Country-wise Sales Analysis
st.subheader("Country-wise Sales Analysis")

country_sales = (
    filtered_data.groupby("Country")["Revenue"]
    .sum()
    .reset_index()
    .sort_values(by="Revenue", ascending=False)
)

st.write("Revenue generated by each country")
st.dataframe(country_sales, width="stretch")

# Interactive Country-wise Revenue Chart
st.subheader("Interactive Country-wise Revenue")
fig = px.bar(
    country_sales.head(10),
    x="Country",
    y="Revenue",
    title="Top 10 Countries by Revenue",
    color="Revenue",
    color_continuous_scale=["#BFDBFE", "#2563EB", "#17365D"],
    labels={
        "Country": "Country",
        "Revenue": "Revenue (£)"
    },
    hover_data={"Revenue": ":,.2f"}
)

fig.update_layout(
    template="plotly_white",
    xaxis_tickangle=-45,
    hovermode="x unified",
    title_font_size=20,
    title_font_color="#17365D"
)

st.plotly_chart(fig, width="stretch")




# ==========================================
# SQL ANALYSIS USING FILTERED DATA
# ==========================================

# Create an in-memory SQLite database using filtered dashboard data
sql_connection = sqlite3.connect(":memory:")

filtered_data.to_sql(
    "filtered_transactions",
    sql_connection,
    index=False,
    if_exists="replace"
)

# ==========================================
# TOP 10 CUSTOMERS BY REVENUE USING SQL
# ==========================================

st.subheader("Top 10 Customers by Revenue (SQL)")

top_customers = pd.read_sql_query(
    """
    SELECT
        CustomerID,
        Country,
        COUNT(DISTINCT InvoiceNo) AS TotalOrders,
        SUM(Revenue) AS TotalRevenue
    FROM filtered_transactions
    GROUP BY CustomerID, Country
    ORDER BY TotalRevenue DESC
    LIMIT 10
    """,
    sql_connection
)

st.write("Top 10 customers based on selected filters")

st.dataframe(
    top_customers,
    width="stretch",
    hide_index=True
)

# Interactive Customer Revenue Chart
fig = px.bar(
    top_customers,
    x="CustomerID",
    y="TotalRevenue",
    title="Top 10 Customers by Revenue",
    color="TotalRevenue",
    color_continuous_scale=["#BFDBFE", "#2563EB", "#17365D"],
    text_auto=".2s",
    labels={
        "CustomerID": "Customer ID",
        "TotalRevenue": "Revenue (£)"
    }
)

fig.update_layout(
    template="plotly_white",
    title_font_size=20,
    title_font_color="#17365D",
    xaxis_title="Customer ID",
    yaxis_title="Revenue (£)",
    hovermode="x unified"
)

st.plotly_chart(fig, width="stretch")

# ==========================================
# COUNTRY-WISE REVENUE USING SQL
# ==========================================

st.subheader("Country-wise Revenue (SQL)")

country_revenue = pd.read_sql_query(
    """
    SELECT
        Country,
        COUNT(DISTINCT InvoiceNo) AS TotalOrders,
        SUM(Revenue) AS TotalRevenue
    FROM filtered_transactions
    GROUP BY Country
    ORDER BY TotalRevenue DESC
    """,
    sql_connection
)

st.write("Country-wise revenue based on selected filters")

st.dataframe(
    country_revenue,
    width="stretch",
    hide_index=True
)

# Interactive Country Revenue Chart
fig = px.bar(
    country_revenue.head(10),
    x="Country",
    y="TotalRevenue",
    title="Top 10 Countries by Revenue (SQL)",
    color="TotalRevenue",
    color_continuous_scale=["#BAE6FD", "#0EA5E9", "#075985"],
    text_auto=".2s",
    labels={
        "Country": "Country",
        "TotalRevenue": "Revenue (£)"
    }
)

fig.update_layout(
    template="plotly_white",
    xaxis_tickangle=-45,
    title_font_size=20,
    title_font_color="#17365D",
    xaxis_title="Country",
    yaxis_title="Revenue (£)",
    hovermode="x unified"
)

st.plotly_chart(fig, width="stretch")

# Close temporary SQL database
sql_connection.close()



# Additional Business Metrics
st.subheader("Additional Business Metrics")

average_order_value = (
    filtered_data.groupby("InvoiceNo")["Revenue"].sum().mean()
)

total_units_sold = filtered_data["Quantity"].sum()

average_customer_revenue = (
    total_revenue / total_customers
    if total_customers > 0 else 0
)


# Professional Business Metrics Cards

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="🛍️ Average Order Value",
        value=(
            f"£{average_order_value:,.2f}"
            if pd.notna(average_order_value)
            else "£0.00"
        )
    )

with col2:
    st.metric(
        label="📦 Total Units Sold",
        value=f"{total_units_sold:,}"
    )

with col3:
    st.metric(
        label="💷 Average Revenue per Customer",
        value=f"£{average_customer_revenue:,.2f}"
    )

# Customer Segmentation Analysis
st.subheader("Customer Segmentation Analysis")

segments = pd.read_csv("reports/segment_summary.csv")

st.write("Customer Distribution by Segment")

st.dataframe(
    segments,
    width="stretch",
    hide_index=True,
    column_config={
        "Segment": st.column_config.TextColumn(
            "Customer Segment"
        ),
        "count": st.column_config.NumberColumn(
            "Number of Customers",
            format="%d"
        )
    }
)


# Interactive Customer Segmentation Donut Chart
st.subheader("Interactive Customer Segment Distribution")

fig = px.pie(
    segments,
    names="Segment",
    values="count",
    title="Customer Distribution by Segment",
    hole=0.5,
    color_discrete_sequence=[
        "#2563EB",
        "#0EA5E9",
        "#14B8A6",
        "#F59E0B",
        "#8B5CF6",
        "#EC4899"
    ]
)

fig.update_traces(
    textinfo="label+percent",
    textposition="outside",
    hovertemplate=(
        "<b>%{label}</b><br>"
        "Customers: %{value:,}<br>"
        "Percentage: %{percent}<extra></extra>"
    )
)

fig.update_layout(
    template="plotly_white",
    title_font_size=20,
    title_font_color="#17365D",
    showlegend=True
)

st.plotly_chart(fig, width="stretch")



# ==========================================
# PRODUCT PERFORMANCE ANALYSIS
# ==========================================

st.subheader("Product Performance Analysis")

product_analysis = (
    filtered_data.groupby(["StockCode", "Description"])
    .agg({
        "Quantity": "sum",
        "Revenue": "sum"
    })
    .reset_index()
)

# ------------------------------------------
# 1. Top 10 Products by Revenue
# ------------------------------------------

top_revenue = (
    product_analysis
    .sort_values("Revenue", ascending=False)
    .head(10)
)

fig = px.bar(
    top_revenue,
    x="Description",
    y="Revenue",
    title="Top 10 Products by Revenue",
    color="Revenue",
    color_continuous_scale=["#BFDBFE", "#3B82F6", "#17365D"],
    text_auto=".2s",
    labels={
        "Description": "Product",
        "Revenue": "Revenue (£)"
    }
)

fig.update_layout(
    template="plotly_white",
    xaxis_tickangle=-45,
    title_font_size=20,
    title_font_color="#17365D",
    hovermode="x unified"
)

st.plotly_chart(fig, width="stretch")

# ------------------------------------------
# 2. Top 10 Best-Selling Products by Quantity
# ------------------------------------------

top_selling = (
    product_analysis
    .sort_values("Quantity", ascending=False)
    .head(10)
)

st.write("### Top 10 Best-Selling Products")

st.dataframe(
    top_selling,
    width="stretch",
    hide_index=True,
    column_config={
        "StockCode": st.column_config.TextColumn(
            "Product Code"
        ),
        "Description": st.column_config.TextColumn(
            "Product Name",
            width="large"
        ),
        "Quantity": st.column_config.NumberColumn(
            "Units Sold",
            format="%d"
        ),
        "Revenue": st.column_config.NumberColumn(
            "Total Revenue (£)",
            format="£%.2f"
        )
    }
)

# Download Filtered Reports
st.subheader("Download Filtered Reports")

col1, col2, col3 = st.columns(3)

with col1:
    st.download_button(
        label="Download Filtered Dataset",
        data=filtered_data.to_csv(index=False).encode("utf-8"),
        file_name="filtered_dataset.csv",
        mime="text/csv"
    )

with col2:
    st.download_button(
        label="Download Product Analysis",
        data=product_analysis.to_csv(index=False).encode("utf-8"),
        file_name="product_analysis.csv",
        mime="text/csv"
    )

with col3:
    st.download_button(
        label="Download Country Sales",
        data=country_sales.to_csv(index=False).encode("utf-8"),
        file_name="country_sales.csv",
        mime="text/csv"
    )

# Customer Churn Prediction

# ==========================================
# CUSTOMER CHURN PREDICTION
# ==========================================

st.subheader("Customer Churn Prediction")

st.write(
    "Enter customer purchasing details to predict "
    "whether the customer may churn."
)

project_root = Path(__file__).resolve().parent.parent

if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from models.churn_predictor import score

col1, col2 = st.columns(2)

with col1:
    st.metric("Model", "Random Forest")

with col2:
    st.metric("Test Accuracy", "62.46%")

st.divider()

st.write("### Enter Customer Details")

col1, col2 = st.columns(2)

with col1:
    total_orders = st.number_input(
        "Total Orders",
        min_value=1,
        value=16
    )

    total_revenue_input = st.number_input(
        "Total Revenue (£)",
        min_value=0.0,
        value=4900.97
    )

    total_quantity = st.number_input(
        "Total Quantity",
        min_value=1,
        value=2938
    )

with col2:
    recency = st.number_input(
        "Days Since Last Purchase",
        min_value=0,
        value=22
    )

    average_order_value_input = st.number_input(
        "Average Order Value (£)",
        min_value=0.0,
        value=306.31
    )

st.divider()

if st.button("Predict Customer Churn", type="primary"):

    customer = [
        total_orders,
        total_revenue_input,
        total_quantity,
        recency,
        average_order_value_input
    ]

    prediction_scores = score(customer)

    predicted_class = max(
        range(len(prediction_scores)),
        key=lambda i: prediction_scores[i]
    )

    st.subheader("Prediction Result")

    if predicted_class == 1:
        st.error("⚠️ Customer May Churn")

        st.write(
            "Consider customer retention campaigns, "
            "personalized offers and follow-up communication."
        )

    else:
        st.success("✅ Customer May Not Churn")

        st.write(
            "The customer is predicted to be less likely "
            "to churn based on the supplied information."
        )

    st.write("### Customer Details")

    customer_results = pd.DataFrame({
        "Customer Metric": [
            "Total Orders",
            "Total Revenue (£)",
            "Total Quantity",
            "Days Since Last Purchase",
            "Average Order Value (£)"
        ],
        "Value": [
            total_orders,
            round(total_revenue_input, 2),
            total_quantity,
            recency,
            round(average_order_value_input, 2)
        ]
    })

    st.dataframe(
        customer_results,
        width="stretch",
        hide_index=True
    )

    st.caption(
        "This is a baseline prediction, not a guarantee. "
        "Model scores are not calibrated churn probabilities."
    )


# Sales Forecasting Analysis

# ==========================================
# SALES FORECASTING ANALYSIS
# ==========================================

st.subheader("Sales Forecasting Analysis")

forecast_data = pd.read_csv(
    "reports/moving_average_forecast.csv"
)

next_month_prediction = pd.read_csv(
    "reports/next_month_sales_prediction.csv"
)

st.write(
    "Analyze historical sales trends and estimated "
    "future revenue using the Moving Average method."
)

# ==========================================
# NEXT MONTH SALES PREDICTION
# ==========================================

st.write("### Next Month Sales Prediction")

if not next_month_prediction.empty:

    # Display forecast result table
    st.dataframe(
        next_month_prediction,
        width="stretch",
        hide_index=True
    )

    # Display forecast KPI if a numeric prediction exists
    numeric_forecast_columns = (
        next_month_prediction
        .select_dtypes(include="number")
        .columns.tolist()
    )

    if numeric_forecast_columns:
        forecast_value = next_month_prediction[
            numeric_forecast_columns[0]
        ].iloc[0]

        if pd.notna(forecast_value):
            st.metric(
                "Predicted Next Month Revenue",
                f"£{forecast_value:,.2f}"
            )

else:
    st.warning("No next month prediction available.")

st.divider()

# ==========================================
# HISTORICAL FORECAST RESULTS
# ==========================================

st.write("### Historical Moving Average Forecast")

if not forecast_data.empty:

    st.dataframe(
        forecast_data,
        width="stretch",
        hide_index=True
    )

else:
    st.warning("No historical forecast data available.")

st.divider()


st.write("### Interactive Sales Forecast Trend")

if not forecast_data.empty:

    # Calculate actual monthly sales
    actual_sales = (
        data.groupby(data["InvoiceDate"].dt.to_period("M"))["Revenue"]
        .sum()
        .reset_index()
    )

    actual_sales["Month"] = actual_sales["InvoiceDate"].astype(str)

    # Merge actual sales with moving average forecast
    forecast_chart = actual_sales.merge(
        forecast_data,
        on="Month",
        how="left"
    )

    # Create interactive chart
    fig = px.line(
        forecast_chart,
        x="Month",
        y=["Revenue_x", "Revenue_y"],
        title="Actual Monthly Sales vs Moving Average Forecast",
        markers=True,
        labels={
            "Month": "Month",
            "value": "Revenue (£)",
            "variable": "Sales Type",
            "Revenue_x": "Actual Sales",
            "Revenue_y": "Moving Average Forecast"
        }
    )

    fig.update_layout(
        template="plotly_white",
        hovermode="x unified",
        legend_title="Sales Type"
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.warning("No forecast data available.")


# Product Recommendation System
st.header("Product Recommendation System")

st.write(
    "Enter a product code to find products frequently "
    "purchased together by customers."
)

# Load product recommendation data only once
@st.cache_data
def load_product_matrix():
    return pd.read_csv("reports/product_cooccurrence.csv")


product_matrix = load_product_matrix()

product_code = st.text_input(
    "Enter Product Code",
    value="22386"
).strip()

if st.button("Recommend Products"):

    matching_product = product_matrix[
        product_matrix["StockCode"].astype(str).str.strip() == product_code
    ]

    if matching_product.empty:
        st.warning("Product code not found.")

    else:
        # Get recommendations for the selected product
        recommendations = matching_product.iloc[0].drop(
            labels=["StockCode"]
        )

        # Convert values to numbers
        recommendations = pd.to_numeric(
            recommendations, errors="coerce"
        ).fillna(0)

        # Remove the selected product itself
        recommendations = recommendations.drop(
            labels=[product_code], errors="ignore"
        )

        # Sort recommendations by purchase frequency
        recommendations = recommendations.sort_values(
            ascending=False
        )

        # Select top 5 products
        top_recommendations = recommendations.head(5)

        # Remove products with zero co-occurrence
        top_recommendations = top_recommendations[
            top_recommendations > 0
        ]

        if top_recommendations.empty:
            st.warning("No recommendations found.")

        else:
            recommendation_data = pd.DataFrame({
                "Recommended_Product": top_recommendations.index,
                "Invoices_Together": top_recommendations.values
            })

            st.success("Product recommendations generated!")

            
            st.dataframe(
              recommendation_data,
              width="stretch",
              hide_index=True,
              column_config={
             "Recommended_Product": st.column_config.TextColumn(
             "Recommended Product Code"
                   ),
            "Invoices_Together": st.column_config.NumberColumn(
            "Invoices Purchased Together",
            format="%d"
                    )
                    }
            )


            # Interactive Plotly chart
            fig = px.bar(
                recommendation_data,
                x="Recommended_Product",
                y="Invoices_Together",
                title="Top 5 Frequently Purchased Together Products",
                color="Invoices_Together",
                text="Invoices_Together",
                labels={
                    "Recommended_Product": "Recommended Product",
                    "Invoices_Together": "Invoices Together"
                }
            )

            fig.update_layout(
                template="plotly_white",
                xaxis_tickangle=-45
            )

            st.plotly_chart(fig, width="stretch")

# Dashboard Footer
st.divider()

st.markdown(
    """
    <div style="text-align: center; color: gray;">
        <p><b>E-commerce Intelligence Dashboard</b></p>
        <p>Built using Python | Pandas | Scikit-learn | Streamlit | SQLite | Plotly</p>
        <p>Customer Analytics and Predictive Insights</p>
    </div>
    """,
    unsafe_allow_html=True
)

