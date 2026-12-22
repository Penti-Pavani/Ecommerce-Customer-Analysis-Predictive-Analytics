
import os
import sqlite3
import pandas as pd

# Official UCI Online Retail dataset
DATASET_URL = (
    "https://archive.ics.uci.edu/"
    "ml/machine-learning-databases/00352/Online%20Retail.xlsx"
)

# Create required folders
os.makedirs("database", exist_ok=True)

# Download and load original dataset
print("Downloading original dataset...")
data = pd.read_excel(DATASET_URL)

print("Original dataset shape:", data.shape)

# Apply the same cleaning steps
clean_data = data.copy()

clean_data = clean_data.drop_duplicates()

clean_data = clean_data[
    ~clean_data["InvoiceNo"].astype(str).str.startswith("C")
]

clean_data = clean_data[clean_data["Quantity"] > 0]
clean_data = clean_data[clean_data["UnitPrice"] > 0]

clean_data = clean_data.dropna(
    subset=["CustomerID", "Description"]
)

print("Cleaned dataset shape:", clean_data.shape)

# Create SQLite database
connection = sqlite3.connect("database/ecommerce.db")

clean_data.to_sql(
    "transactions",
    connection,
    if_exists="replace",
    index=False
)

cursor = connection.cursor()
cursor.execute("SELECT COUNT(*) FROM transactions")

total_records = cursor.fetchone()[0]

connection.close()

print("Database created successfully!")
print("Total records stored:", total_records)
