
import sqlite3
import pandas as pd

# Load cleaned dataset
data = pd.read_csv(
    "data/processed/cleaned_online_retail.csv"
)

# Connect to SQLite database
connection = sqlite3.connect(
    "database/ecommerce.db"
)

# Create transactions table
data.to_sql(
    "transactions",
    connection,
    if_exists="replace",
    index=False
)

# Verify stored records
cursor = connection.cursor()
cursor.execute("SELECT COUNT(*) FROM transactions")

total_records = cursor.fetchone()[0]

print("Database created successfully!")
print("Transactions table created successfully!")
print("Total records stored:", total_records)

connection.close()