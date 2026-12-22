
import pandas as pd

# Load cleaned dataset
data = pd.read_csv("data/processed/cleaned_online_retail.csv")

print("Dataset loaded successfully!")

# Display first five rows
print(data.head())

# Calculate total revenue
data["Revenue"] = data["Quantity"] * data["UnitPrice"]

total_revenue = data["Revenue"].sum()

print("\nTotal Revenue:", total_revenue)

# Count unique customers
total_customers = data["CustomerID"].nunique()

print("\nTotal Customers:", total_customers)

# Count unique products
total_products = data["StockCode"].nunique()

print("\nTotal Products:", total_products)

# Count unique invoices
total_orders = data["InvoiceNo"].nunique()

print("\nTotal Orders:", total_orders)

# Find top 10 best-selling products

top_products = (
    data.groupby("Description")["Quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Best-Selling Products:")
print(top_products)

# Find top 10 highest-spending customers

top_customers = (
    data.groupby("CustomerID")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Highest-Spending Customers:")
print(top_customers)

# Convert InvoiceDate into datetime format
data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"])

# Extract year and month
data["YearMonth"] = data["InvoiceDate"].dt.to_period("M")

# Calculate monthly revenue
monthly_sales = (
    data.groupby("YearMonth")["Revenue"]
    .sum()
)

print("\nMonthly Sales:")
print(monthly_sales)

# Calculate country-wise revenue

country_sales = (
    data.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Countries by Revenue:")
print(country_sales)

import matplotlib.pyplot as plt

# Create monthly sales graph
plt.figure(figsize=(12, 6))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)

plt.grid(True)

plt.tight_layout()

plt.savefig("reports/monthly_sales.png")

plt.show()

# Create top 10 products graph
plt.figure(figsize=(12, 7))

top_products.sort_values().plot(kind="barh")

plt.title("Top 10 Best-Selling Products")
plt.xlabel("Quantity Sold")
plt.ylabel("Product Name")

plt.tight_layout()

plt.savefig("reports/top_products.png")

plt.show()
# Save top customers analysis
top_customers.to_csv("reports/top_customers.csv")

# Save top products analysis
top_products.to_csv("reports/top_products.csv")

print("\nEDA reports saved successfully!")