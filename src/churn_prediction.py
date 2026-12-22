import pandas as pd

# Load cleaned dataset
data = pd.read_csv("data/processed/cleaned_online_retail.csv")

# Convert InvoiceDate into datetime
data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"])

print("Dataset loaded successfully!")
print("Dataset shape:", data.shape)

print(data.head())
# Calculate revenue
data["Revenue"] = data["Quantity"] * data["UnitPrice"]

# Create customer-level features
customer_data = data.groupby("CustomerID").agg({
    "InvoiceDate": "max",
    "InvoiceNo": "nunique",
    "Revenue": "sum",
    "Quantity": "sum"
})

# Rename columns
customer_data.columns = [
    "LastPurchaseDate",
    "TotalOrders",
    "TotalRevenue",
    "TotalQuantity"
]

print("\nCustomer-level dataset:")
print(customer_data.head())

print("\nTotal customers:", len(customer_data))
# Find the latest date in the dataset
reference_date = data["InvoiceDate"].max()

# Calculate days since last purchase
customer_data["DaysSinceLastPurchase"] = (
    reference_date - customer_data["LastPurchaseDate"]
).dt.days

print("\nCustomer inactivity:")
print(customer_data[
    ["LastPurchaseDate", "DaysSinceLastPurchase"]
].head(10))
# Create churn labels
customer_data["Churn"] = (
    customer_data["DaysSinceLastPurchase"] > 90
).astype(int)

print("\nChurn prediction labels:")
print(customer_data[
    ["DaysSinceLastPurchase", "Churn"]
].head(10))

# Count churned and active customers
print("\nChurn distribution:")
print(customer_data["Churn"].value_counts())

print("\nChurn percentage:")
print(customer_data["Churn"].value_counts(normalize=True) * 100)

# Define the prediction cutoff date
latest_date = data["InvoiceDate"].max().normalize()
cutoff_date = latest_date - pd.Timedelta(days=90)

# Separate past transactions and future transactions
historical_data = data[data["InvoiceDate"] < cutoff_date].copy()
future_data = data[data["InvoiceDate"] >= cutoff_date].copy()

print("\nPrediction cutoff date:", cutoff_date)
print("Historical transactions:", len(historical_data))
print("Future transactions:", len(future_data))

# Create features using historical transactions only
model_data = historical_data.groupby("CustomerID").agg({
    "InvoiceDate": "max",
    "InvoiceNo": "nunique",
    "Revenue": "sum",
    "Quantity": "sum"
})

model_data.columns = [
    "LastPurchaseDate",
    "TotalOrders",
    "TotalRevenue",
    "TotalQuantity"
]

# Calculate recency at the cutoff date
model_data["Recency"] = (
    cutoff_date - model_data["LastPurchaseDate"]
).dt.days

# Calculate average order value
model_data["AverageOrderValue"] = (
    model_data["TotalRevenue"] / model_data["TotalOrders"]
)

# Count purchases in the following 90 days
future_orders = future_data.groupby("CustomerID")["InvoiceNo"].nunique()

model_data["FutureOrders"] = (
    future_orders.reindex(model_data.index).fillna(0).astype(int)
)

# Create churn labels
model_data["Churn"] = (
    model_data["FutureOrders"] == 0
).astype(int)

# Remove columns that should not be model inputs
model_data = model_data.drop(
    columns=["LastPurchaseDate", "FutureOrders"]
)

print("\nMachine Learning Dataset:")
print(model_data.head())

print("\nDataset shape:", model_data.shape)
print("\nChurn distribution:")
print(model_data["Churn"].value_counts())

# Save the dataset
model_data.to_csv("data/processed/churn_training_data.csv")

print("\nChurn training dataset saved successfully!")
