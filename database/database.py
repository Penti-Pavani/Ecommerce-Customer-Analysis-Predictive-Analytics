
import sqlite3
import pandas as pd

# Connect to the database
def get_connection():
    return sqlite3.connect("database/ecommerce.db")

# Get total transaction count
def get_transaction_count():
    connection = get_connection()

    count = pd.read_sql_query(
        "SELECT COUNT(*) AS total FROM transactions",
        connection
    )

    connection.close()

    return count.iloc[0]["total"]

# Get sample transactions
def get_transactions(limit=5):
    connection = get_connection()

    data = pd.read_sql_query(
        f"SELECT * FROM transactions LIMIT {int(limit)}",
        connection
    )

    connection.close()

    return data

# Get transactions for a specific customer
def get_customer_transactions(customer_id):
    connection = get_connection()

    data = pd.read_sql_query(
        "SELECT * FROM transactions WHERE CustomerID = ?",
        connection,
        params=(customer_id,)
    )

    connection.close()

    return data

# Calculate revenue for a specific customer
def get_customer_revenue(customer_id):
    connection = get_connection()

    result = pd.read_sql_query(
        """
        SELECT SUM(Quantity * UnitPrice) AS TotalRevenue
        FROM transactions
        WHERE CustomerID = ?
        """,
        connection,
        params=(customer_id,)
    )

    connection.close()

    return result.iloc[0]["TotalRevenue"]

# Run database tests
if __name__ == "__main__":

    print("Database connection successful!")

    print(
        "\nTotal transactions:",
        get_transaction_count()
    )

    print("\nSample transactions:")
    print(get_transactions())

    print("\nCustomer transaction details:")
    customer_data = get_customer_transactions(17850.0)
    print(customer_data)

    print("\nCustomer total revenue:")
    print(get_customer_revenue(17850.0))