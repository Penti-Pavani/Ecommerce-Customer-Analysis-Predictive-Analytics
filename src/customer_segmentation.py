
import pandas as pd

# Load cleaned dataset
data = pd.read_csv("data/processed/cleaned_online_retail.csv")

# Convert InvoiceDate into datetime format
data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"])

# Calculate revenue
data["Revenue"] = data["Quantity"] * data["UnitPrice"]

# Set reference date
reference_date = data["InvoiceDate"].max() + pd.Timedelta(days=1)

# Calculate RFM values for each customer
rfm = data.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (reference_date - x.max()).days,
    "InvoiceNo": "nunique",
    "Revenue": "sum"
})

# Rename columns
rfm.columns = ["Recency", "Frequency", "Monetary"]

# Display first 10 customers
print("\nCustomer RFM Analysis:")
print(rfm.head(10))

# Display dataset shape
print("\nRFM Dataset Shape:", rfm.shape)

# Calculate RFM scores

rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"),
    4,
    labels=[4, 3, 2, 1]
)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
)

rfm["M_Score"] = pd.qcut(
    rfm["Monetary"].rank(method="first"),
    4,
    labels=[1, 2, 3, 4]
)

# Display RFM scores
print("\nRFM Scores:")
print(rfm.head(10))

# Display average RFM scores
print("\nAverage RFM Scores:")
print(rfm[["R_Score", "F_Score", "M_Score"]].astype(int).mean())

# Create customer segments

def customer_segment(row):

    if row["R_Score"] >= 3 and row["F_Score"] >= 3 and row["M_Score"] >= 3:
        return "Champions"

    elif row["R_Score"] >= 3 and row["F_Score"] >= 3:
        return "Loyal Customers"

    elif row["R_Score"] <= 2 and row["F_Score"] >= 3:
        return "At Risk"

    elif row["M_Score"] >= 3:
        return "Big Spenders"

    elif row["R_Score"] <= 2 and row["F_Score"] <= 2:
        return "Hibernating"

    else:
        return "Regular Customers"


# Apply segmentation
rfm["Segment"] = rfm.apply(customer_segment, axis=1)

# Count customers in each segment
segment_counts = rfm["Segment"].value_counts()

print("\nCustomer Segmentation Results:")
print(segment_counts)

# Display sample customer segments
print("\nCustomer Segment Details:")
print(rfm.head(10))

# Save customer segmentation results
rfm.to_csv("reports/customer_segments.csv")

# Save segment counts
segment_counts.to_csv("reports/segment_summary.csv")

print("\nCustomer segmentation reports saved successfully!")
