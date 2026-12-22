
import pandas as pd

# Load original dataset
data = pd.read_excel("data/raw/Online Retail.xlsx")

print("Original dataset shape:", data.shape)

print(data.head())
print("\nMissing values:")
print(data.isnull().sum())
duplicates = data.duplicated().sum()
print("\nDuplicate records:", duplicates)
cancelled = data[
    data["InvoiceNo"].astype(str).str.startswith("C")
]
print("\nCancelled records:", len(cancelled))
print("Invalid quantities:", (data["Quantity"] <= 0).sum())
print("Invalid prices:", (data["UnitPrice"] <= 0).sum())

# Create a copy of the original dataset
clean_data = data.copy()

# Remove duplicate records
clean_data = clean_data.drop_duplicates()

# Remove cancelled invoices
clean_data = clean_data[
    ~clean_data["InvoiceNo"].astype(str).str.startswith("C")
]

# Remove zero and negative quantities
clean_data = clean_data[clean_data["Quantity"] > 0]

# Remove zero and negative prices
clean_data = clean_data[clean_data["UnitPrice"] > 0]

# Remove missing CustomerID and Description
clean_data = clean_data.dropna(
    subset=["CustomerID", "Description"]
)

# Display cleaned dataset shape
print("\nCleaned dataset shape:", clean_data.shape)

# Check remaining missing values
print("\nRemaining missing values:")
print(clean_data.isnull().sum())

# Save cleaned dataset
clean_data.to_csv(
    "data/processed/cleaned_online_retail.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")