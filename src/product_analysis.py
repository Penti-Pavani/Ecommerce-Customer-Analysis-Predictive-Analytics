
import pandas as pd

# Load cleaned dataset
data = pd.read_csv("data/processed/cleaned_online_retail.csv")

print("Dataset loaded successfully!")

# Calculate revenue
data["Revenue"] = data["Quantity"] * data["UnitPrice"]

# Group products and calculate performance
product_analysis = data.groupby(
    ["StockCode", "Description"]
).agg({
    "Quantity": "sum",
    "Revenue": "sum"
})

# Sort by quantity sold
top_selling_products = product_analysis.sort_values(
    by="Quantity",
    ascending=False
)

# Sort by revenue
top_revenue_products = product_analysis.sort_values(
    by="Revenue",
    ascending=False
)

print("\nTop 10 Best-Selling Products:")
print(top_selling_products.head(10))

print("\nTop 10 Highest-Revenue Products:")
print(top_revenue_products.head(10))

print("\nTotal Unique Products:", len(product_analysis))

import matplotlib.pyplot as plt

# Convert product analysis into a normal DataFrame
product_data = product_analysis.reset_index()

# Top 10 products by quantity
top_quantity = product_data.sort_values(
    by="Quantity",
    ascending=False
).head(10)

plt.figure(figsize=(11, 6))

plt.barh(
    top_quantity["Description"],
    top_quantity["Quantity"]
)

plt.title("Top 10 Best-Selling Products")
plt.xlabel("Quantity Sold")
plt.ylabel("Product")
plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig("reports/top_selling_products.png")
plt.show()

# Top 10 products by revenue
top_revenue = product_data.sort_values(
    by="Revenue",
    ascending=False
).head(10)

plt.figure(figsize=(11, 6))

plt.barh(
    top_revenue["Description"],
    top_revenue["Revenue"]
)

plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Product")
plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig("reports/top_revenue_products.png")
plt.show()

print("Product analysis graphs saved successfully!")
# Save product analysis reports

top_quantity.to_csv(
    "reports/top_selling_products.csv",
    index=False
)

top_revenue.to_csv(
    "reports/top_revenue_products.csv",
    index=False
)

product_data.to_csv(
    "reports/all_product_analysis.csv",
    index=False
)

print("\nProduct analysis reports saved successfully!")

# Monthly product sales analysis

# Convert InvoiceDate into datetime
data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"])

# Extract month
data["Month"] = data["InvoiceDate"].dt.to_period("M")

# Calculate monthly revenue for each product
monthly_product_sales = data.groupby(
    ["Month", "Description"]
).agg({
    "Quantity": "sum",
    "Revenue": "sum"
}).reset_index()

print("\nMonthly Product Sales:")
print(monthly_product_sales.head(10))

# Save monthly product analysis
monthly_product_sales.to_csv(
    "reports/monthly_product_sales.csv",
    index=False
)

print("\nMonthly product analysis saved successfully!")


# Monthly sales trend for top 5 products

top_5_products = (
    product_data.nlargest(5, "Quantity")["Description"].tolist()
)

trend_data = monthly_product_sales[
    monthly_product_sales["Description"].isin(top_5_products)
]

# Pivot data for visualization
trend_pivot = trend_data.pivot(
    index="Month",
    columns="Description",
    values="Quantity"
).fillna(0)

# Create trend graph
plt.figure(figsize=(13, 6))

for product in trend_pivot.columns:
    plt.plot(
        trend_pivot.index.astype(str),
        trend_pivot[product],
        marker="o",
        label=product
    )

plt.title("Monthly Sales Trends - Top 5 Products")
plt.xlabel("Month")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=45)
plt.legend(fontsize=8)
plt.grid(True)
plt.tight_layout()

plt.savefig("reports/monthly_product_trends.png")
plt.show()

print("\nMonthly product trend graph saved successfully!")
