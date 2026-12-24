import sys
import sqlite3
import subprocess
from pathlib import Path
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="E-commerce Predictive Analytics", page_icon="🛒",
                   layout="wide", initial_sidebar_state="expanded")
ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
DB_PATH = ROOT / "database" / "ecommerce.db"
REPORTS = ROOT / "reports"

st.markdown("""
<style>
.stApp {background: #F0F5FB; color: #17365D;}
.block-container {max-width:1500px; padding-top:2rem; padding-bottom:3rem;}
[data-testid="stSidebar"] {background:#FFFFFF; border-right:1px solid #DCE5F0;}
h1,h2,h3 {color:#17365D !important;}
[data-testid="stMetric"] {background:white; border:1px solid #DCE5F0;
 border-top:4px solid #2563EB; border-radius:15px; padding:18px;
 box-shadow:0 4px 12px rgba(0,0,0,.06); min-height:110px;}
[data-testid="stMetricValue"] {color:#17365D; font-weight:700;}
.stButton > button, .stDownloadButton > button,
[data-testid="stFormSubmitButton"] button {background:#2563EB; color:white;
 border:none; border-radius:9px; font-weight:600; padding:10px 20px;}
.stButton > button:hover, .stDownloadButton > button:hover,
[data-testid="stFormSubmitButton"] button:hover {background:#1D4ED8; color:white;}
[data-testid="stPlotlyChart"] {background:white; border:1px solid #E2E8F0;
 border-radius:14px; padding:10px;}
.dashboard-header {background:linear-gradient(110deg,#123B60,#2563EB,#38BDF8);
 padding:28px; border-radius:18px; margin-bottom:20px;
 box-shadow:0 5px 15px rgba(37,99,235,.2);}
.project-title {color:white !important; font-size:38px; font-weight:800; line-height:1.3;}
.project-subtitle {color:#E0F2FE; font-size:16px; margin-top:6px;}
.header-divider {border:0; border-top:1px solid rgba(255,255,255,.4); margin:18px 0;}
.page-title {color:white !important; font-size:26px; font-weight:700;}
.page-description {color:#DBEAFE; font-size:14px; margin-top:5px;}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    if not DB_PATH.exists():
        subprocess.run([sys.executable, str(ROOT / "database" / "create_database.py")],
                       cwd=str(ROOT), check=True)
    with sqlite3.connect(DB_PATH) as conn:
        df = pd.read_sql_query("SELECT * FROM transactions", conn)
    df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"], errors="coerce")
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")
    df["Revenue"] = df["Quantity"] * df["UnitPrice"]
    return df

def dashboard_header(title, subtitle):
    st.markdown(f"""
<div class="dashboard-header">
<div class="project-title">E-commerce Predictive Analytics</div>
<div class="project-subtitle">Business Intelligence &amp; Machine Learning Dashboard</div>
<hr class="header-divider">
<div class="page-title">{title}</div>
<div class="page-description">{subtitle}</div>
</div>
""", unsafe_allow_html=True)

def get_monthly_sales(df):
    return (df.dropna(subset=["InvoiceDate"])
            .groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"]
            .sum().reset_index().assign(InvoiceDate=lambda x: x["InvoiceDate"].astype(str)))

def style_chart(fig):
    fig.update_layout(template="plotly_white", paper_bgcolor="white",
                      plot_bgcolor="white", font=dict(family="Segoe UI", color="#17365D"),
                      margin=dict(l=30,r=30,t=55,b=50))
    return fig

def show_chart(fig):
    st.plotly_chart(style_chart(fig), width="stretch")

def product_summary(df):
    return (df.groupby(["StockCode", "Description"], dropna=False)
            .agg(Quantity=("Quantity","sum"), Revenue=("Revenue","sum")).reset_index())

def country_summary(df):
    return (df.groupby("Country")["Revenue"].sum().reset_index()
            .sort_values("Revenue", ascending=False))

def csv_download(label, df, filename):
    st.download_button(label, df.to_csv(index=False).encode("utf-8"),
                       file_name=filename, mime="text/csv")

data = load_data()
st.sidebar.title("🛒 E-commerce AI")
st.sidebar.caption("Business Intelligence Platform")
st.sidebar.divider()
page = st.sidebar.radio("MAIN NAVIGATION", [
    "🏠 Dashboard Overview", "📈 Sales Analysis", "👥 Customer Analytics",
    "📦 Product Analytics", "🤖 Churn Prediction", "🔮 Revenue Forecasting",
    "✨ Product Recommendations", "📥 Download Reports"])
st.sidebar.divider()
st.sidebar.subheader("Dashboard Filters")
countries = ["All Countries"] + sorted(data["Country"].dropna().unique().tolist())
selected_country = st.sidebar.selectbox("Select Country", countries)
min_date = data["InvoiceDate"].min().date()
max_date = data["InvoiceDate"].max().date()
selected_dates = st.sidebar.date_input("Select Date Range", value=(min_date,max_date),
                                       min_value=min_date,max_value=max_date)
filtered_data = data.copy()
if selected_country != "All Countries":
    filtered_data = filtered_data[filtered_data["Country"] == selected_country]
if len(selected_dates) == 2:
    start_date, end_date = selected_dates
    dates = filtered_data["InvoiceDate"].dt.date
    filtered_data = filtered_data[(dates >= start_date) & (dates <= end_date)]
elif len(selected_dates) == 1:
    st.sidebar.info("Select an end date to apply the date range.")

total_revenue = filtered_data["Revenue"].sum()
total_transactions = filtered_data["InvoiceNo"].nunique()
total_customers = filtered_data["CustomerID"].nunique()
total_products = filtered_data["StockCode"].nunique()

if page == "🏠 Dashboard Overview":
    dashboard_header("Dashboard Overview", "Business performance and predictive insights")
    st.subheader("Business Performance Overview")
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("💰 Total Revenue", f"£{total_revenue:,.2f}")
    c2.metric("👥 Total Customers", f"{total_customers:,}")
    c3.metric("🧾 Transactions", f"{total_transactions:,}")
    c4.metric("📦 Total Products", f"{total_products:,}")
    st.divider()
    st.subheader("Monthly Revenue Trend")
    monthly = get_monthly_sales(filtered_data)
    if not monthly.empty:
        show_chart(px.area(monthly,x="InvoiceDate",y="Revenue",
                           labels={"InvoiceDate":"Month","Revenue":"Revenue (£)"},
                           color_discrete_sequence=["#2563EB"]))
    else:
        st.info("No transactions match the selected filters.")
    st.divider()
    st.subheader("Business Metrics")
    c1,c2,c3 = st.columns(3)
    c1.metric("Average Order Value", f"£{total_revenue/total_transactions if total_transactions else 0:,.2f}")
    c2.metric("Units Sold", f"{filtered_data['Quantity'].sum():,.0f}")
    c3.metric("Revenue per Customer", f"£{total_revenue/total_customers if total_customers else 0:,.2f}")
    with st.expander("📋 View Filtered Dataset"):
        st.dataframe(filtered_data.head(100), width="stretch", hide_index=True)

elif page == "📈 Sales Analysis":
    dashboard_header("Sales Analysis", "Monthly sales and country-wise performance")
    st.subheader("Monthly Sales Trend")
    monthly = get_monthly_sales(filtered_data)
    if not monthly.empty:
        show_chart(px.line(monthly,x="InvoiceDate",y="Revenue",markers=True,
                           labels={"InvoiceDate":"Month","Revenue":"Revenue (£)"},
                           color_discrete_sequence=["#2563EB"]))
    st.divider()
    st.subheader("Country-wise Revenue")
    country_sales = country_summary(filtered_data)
    if not country_sales.empty:
        show_chart(px.bar(country_sales.head(10),x="Country",y="Revenue",
                          color_discrete_sequence=["#2563EB"]))
    with st.expander("Country Sales Table"):
        st.dataframe(country_sales,width="stretch",hide_index=True)
    st.subheader("Country Revenue using SQL")
    with sqlite3.connect(":memory:") as conn:
        filtered_data.to_sql("transactions",conn,index=False)
        result = pd.read_sql_query("""
            SELECT Country, COUNT(DISTINCT InvoiceNo) AS TotalOrders,
            SUM(Revenue) AS TotalRevenue FROM transactions
            GROUP BY Country ORDER BY TotalRevenue DESC
        """,conn)
    st.dataframe(result,width="stretch",hide_index=True)

elif page == "👥 Customer Analytics":
    dashboard_header("Customer Analytics", "Customer segmentation and SQL insights")
    st.subheader("Top 10 Customers by Revenue")
    with sqlite3.connect(":memory:") as conn:
        filtered_data.to_sql("transactions",conn,index=False)
        top = pd.read_sql_query("""
            SELECT CustomerID, Country, COUNT(DISTINCT InvoiceNo) AS TotalOrders,
            SUM(Revenue) AS TotalRevenue FROM transactions
            WHERE CustomerID IS NOT NULL GROUP BY CustomerID, Country
            ORDER BY TotalRevenue DESC LIMIT 10
        """,conn)
    if not top.empty:
        top["CustomerID"] = top["CustomerID"].astype(str).str.replace(r"\.0$","",regex=True)
        fig = px.bar(top,x="CustomerID",y="TotalRevenue",text_auto=".2s",
                     labels={"CustomerID":"Customer ID","TotalRevenue":"Revenue (£)"},
                     color_discrete_sequence=["#2563EB"])
        fig.update_xaxes(type="category",side="bottom",tickangle=0)
        fig.update_traces(textposition="outside")
        show_chart(fig)
        st.dataframe(top,width="stretch",hide_index=True)
    else:
        st.info("No customers found for these filters.")
    st.divider()
    st.subheader("Customer Segmentation")
    path = REPORTS / "segment_summary.csv"
    if path.exists():
        segments = pd.read_csv(path)
        st.caption("Precomputed segments for the full dataset; filters do not apply.")
        if {"Segment","count"}.issubset(segments.columns):
            show_chart(px.pie(segments,names="Segment",values="count",hole=.55))
        st.dataframe(segments,width="stretch",hide_index=True)
    else:
        st.warning("Segment report not found.")

elif page == "📦 Product Analytics":
    dashboard_header("Product Analytics", "Product performance and sales insights")
    products = product_summary(filtered_data)
    st.subheader("Top 10 Products by Revenue")
    top = products.sort_values("Revenue",ascending=False).head(10)
    if not top.empty:
        fig = px.bar(top,x="Revenue",y="Description",orientation="h",
                     labels={"Revenue":"Revenue (£)","Description":"Product"},
                     color_discrete_sequence=["#2563EB"])
        fig.update_layout(yaxis={"categoryorder":"total ascending"},height=500)
        show_chart(fig)
    st.divider()
    st.subheader("Best-Selling Products")
    st.dataframe(products.sort_values("Quantity",ascending=False).head(10),
                 width="stretch",hide_index=True)

elif page == "🤖 Churn Prediction":
    dashboard_header("Customer Churn Prediction", "Machine learning based customer analysis")
    c1,c2 = st.columns(2)
    c1.metric("Model","Random Forest")
    c2.metric("Test Accuracy","62.46%")
    st.caption("Accuracy reported from the original model evaluation.")
    st.divider()
    st.subheader("Enter Customer Details")
    with st.form("churn_form"):
        c1,c2 = st.columns(2)
        with c1:
            orders = st.number_input("Total Orders",min_value=1,value=16)
            revenue = st.number_input("Total Revenue (£)",min_value=0.0,value=4900.97)
            quantity = st.number_input("Total Quantity",min_value=1,value=2938)
        with c2:
            recency = st.number_input("Days Since Last Purchase",min_value=0,value=22)
            aov = st.number_input("Average Order Value (£)",min_value=0.0,value=306.31)
        predict = st.form_submit_button("Predict Customer Churn")
    if predict:
        try:
            from models.churn_predictor import score
            scores = score([orders,revenue,quantity,recency,aov])
            predicted_class = max(range(len(scores)),key=lambda i:scores[i])
            st.subheader("Prediction Result")
            if predicted_class == 1:
                st.warning("Customer May Churn")
                st.write("Consider personalized offers and retention campaigns.")
            else:
                st.success("Customer May Not Churn")
            st.caption("Baseline model prediction, not a guarantee.")
        except Exception as exc:
            st.error(f"Could not run the churn model: {exc}")

elif page == "🔮 Revenue Forecasting":
    dashboard_header("Revenue Forecasting", "Moving average sales prediction")
    st.caption("Forecasts use the full historical dataset, not the sidebar filters.")
    next_path = REPORTS / "next_month_sales_prediction.csv"
    if next_path.exists():
        prediction = pd.read_csv(next_path)
        st.subheader("Next Month Prediction")
        st.dataframe(prediction,width="stretch",hide_index=True)
        numeric = prediction.select_dtypes(include="number").columns.tolist()
        preferred = [c for c in numeric if any(k in c.lower() for k in ("pred","forecast","revenue","sales"))]
        if not prediction.empty and (preferred or numeric):
            value = prediction[(preferred or numeric)[0]].iloc[0]
            if pd.notna(value):
                st.metric("Predicted Revenue",f"£{value:,.2f}")
    else:
        st.warning("Prediction report not found.")
    path = REPORTS / "moving_average_forecast.csv"
    if path.exists():
        forecast = pd.read_csv(path)
        st.subheader("Historical Forecast")
        st.dataframe(forecast,width="stretch",hide_index=True)
        month = next((c for c in forecast.columns if c.lower() in ("month","invoicedate","date")),None)
        ma = next((c for c in forecast.columns if "moving" in c.lower() or c.lower().startswith("ma")),None)
        if month and ma:
            actual = get_monthly_sales(data).rename(columns={"InvoiceDate":"Month","Revenue":"Actual Revenue"})
            f = forecast[[month,ma]].rename(columns={month:"Month",ma:"Moving Average"})
            f["Month"] = f["Month"].astype(str).str[:7]
            f["Moving Average"] = pd.to_numeric(f["Moving Average"],errors="coerce")
            chart = actual.merge(f,on="Month",how="left")
            show_chart(px.line(chart,x="Month",y=["Actual Revenue","Moving Average"],
                               markers=True,title="Actual vs Moving Average"))
    else:
        st.warning("Forecast report not found.")

elif page == "✨ Product Recommendations":
    dashboard_header("Product Recommendations", "Frequently purchased together products")
    path = REPORTS / "product_cooccurrence.csv"
    if path.exists():
        code = st.text_input("Enter Product Code", value="22386").strip()
        if st.button("Recommend Products"):
            try:
                rec = pd.read_csv(path, dtype=str, keep_default_na=False)
                rec.columns = rec.columns.str.strip()
                required = {"Product_1", "Product_2", "Invoices_Together"}
                if required.issubset(rec.columns):
                    a = rec.loc[rec["Product_1"] == code, ["Product_2", "Invoices_Together"]].rename(columns={"Product_2": "Recommended_Product"})
                    b = rec.loc[rec["Product_2"] == code, ["Product_1", "Invoices_Together"]].rename(columns={"Product_1": "Recommended_Product"})
                    result = pd.concat([a, b], ignore_index=True)
                elif "StockCode" in rec.columns:
                    matches = rec.loc[rec["StockCode"].str.strip() == code]
                    if matches.empty:
                        st.warning("Product code not found in the report.")
                        st.stop()
                    counts = pd.to_numeric(matches.iloc[0].drop(labels=["StockCode"]), errors="coerce").fillna(0)
                    result = pd.DataFrame({"Recommended_Product": counts.index, "Invoices_Together": counts.values})
                else:
                    st.error("Unrecognized recommendation report format.")
                    st.stop()
                result["Invoices_Together"] = pd.to_numeric(result["Invoices_Together"], errors="coerce")
                result = result.loc[(result["Recommended_Product"] != code) & (result["Invoices_Together"] > 0)]
                result = (result.groupby("Recommended_Product", as_index=False)["Invoices_Together"]
                          .max().sort_values("Invoices_Together", ascending=False).head(5))
                if result.empty:
                    st.warning("No co-purchased products found for this code.")
                else:
                    st.success("Recommendations generated.")
                    st.dataframe(result, width="stretch", hide_index=True)
                    show_chart(px.bar(result, x="Recommended_Product", y="Invoices_Together",
                                      labels={"Recommended_Product": "Product Code", "Invoices_Together": "Co-purchase Count"},
                                      color_discrete_sequence=["#2563EB"]))
            except (OSError, ValueError, KeyError) as exc:
                st.error(f"Could not read the recommendation report: {exc}")
        st.caption("Counts come from the saved co-occurrence matrix; self-matches are excluded.")
    else:
        st.warning("Product recommendation report not found.")

elif page == "📥 Download Reports":
    dashboard_header("Download Reports", "Export business analytics data")
    st.subheader("Filtered Transaction Report")
    csv_download("Download Filtered Dataset",filtered_data,"filtered_dataset.csv")
    st.divider()
    st.subheader("Country Sales Report")
    csv_download("Download Country Sales",country_summary(filtered_data),"country_sales.csv")
    st.divider()
    st.subheader("Product Analysis Report")
    csv_download("Download Product Analysis",product_summary(filtered_data),"product_analysis.csv")

st.divider()
st.caption("E-commerce Predictive Analytics Dashboard | Python • Streamlit • SQLite • Machine Learning")
