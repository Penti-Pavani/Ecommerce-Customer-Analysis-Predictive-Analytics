import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

# Load cleaned dataset
data = pd.read_csv("data/processed/cleaned_online_retail.csv")

# Convert InvoiceDate into datetime
data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"])

# Calculate revenue
data["Revenue"] = data["Quantity"] * data["UnitPrice"]

# Reference date
reference_date = data["InvoiceDate"].max() + pd.Timedelta(days=1)

# Create RFM table
rfm = data.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (reference_date - x.max()).days,
    "InvoiceNo": "nunique",
    "Revenue": "sum"
})

rfm.columns = ["Recency", "Frequency", "Monetary"]

print("RFM data created successfully!")
print(rfm.head())
print("\nRFM shape:", rfm.shape)