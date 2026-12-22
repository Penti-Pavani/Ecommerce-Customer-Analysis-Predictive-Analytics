
import pandas as pd
from scipy.sparse import csr_matrix
from pathlib import Path

# Step 1: Define file paths
input_file = "data/processed/cleaned_online_retail.csv"
output_folder = Path("reports")

# Create reports folder if it does not exist
output_folder.mkdir(parents=True, exist_ok=True)

# Step 2: Load cleaned dataset
data = pd.read_csv(input_file)

print("Dataset loaded successfully!")

# Step 3: Select required columns
data = data[["InvoiceNo", "StockCode", "Quantity"]].copy()

# Keep product codes consistent
data["StockCode"] = data["StockCode"].astype(str)

# Step 4: Remove duplicate products within the same invoice
data = data.drop_duplicates(
    subset=["InvoiceNo", "StockCode"]
)

print("\nPrepared Dataset:")
print(data.head())

print("\nTotal Transactions:", data["InvoiceNo"].nunique())
print("Total Products:", data["StockCode"].nunique())

# Step 5: Create transaction-product matrix
basket = data.pivot_table(
    index="InvoiceNo",
    columns="StockCode",
    values="Quantity",
    aggfunc="sum",
    fill_value=0
)

# Step 6: Convert quantities into 1 and 0
basket = (basket > 0).astype(int)

print("\nTransaction-Product Matrix:")
print(basket.head())

print("\nMatrix Shape:", basket.shape)

# Step 7: Convert matrix into sparse format
sparse_basket = csr_matrix(basket.values)

# Step 8: Calculate product co-occurrence
product_cooccurrence = sparse_basket.T @ sparse_basket

# Step 9: Save co-occurrence matrix in WIDE format
cooccurrence_df = pd.DataFrame(
    product_cooccurrence.toarray(),
    index=basket.columns.astype(str),
    columns=basket.columns.astype(str)
)

cooccurrence_df.index.name = "StockCode"

cooccurrence_df.reset_index().to_csv(
    output_folder / "product_cooccurrence.csv",
    index=False
)

print("\nWide-format product co-occurrence matrix saved!")

# Step 10: Extract product pairs
coo = product_cooccurrence.tocoo()

pairs = pd.DataFrame({
    "Product_1": basket.columns[coo.row].astype(str),
    "Product_2": basket.columns[coo.col].astype(str),
    "Invoices_Together": coo.data
})

# Step 11: Remove self-pairs and duplicate pairs
pairs = pairs[
    pairs["Product_1"] < pairs["Product_2"]
].copy()

# Step 12: Sort by purchase frequency
pairs = pairs.sort_values(
    by="Invoices_Together",
    ascending=False
)

# Step 13: Display top 10 product pairs
if pairs.empty:
    print("\nNo product pairs found!")
else:
    print("\nTop 10 Products Purchased Together:")
    print(pairs.head(10))

# Save product pairs separately
pairs.to_csv(
    output_folder / "product_pairs.csv",
    index=False
)

print("\nProduct pairs saved successfully!")

# Step 14: Create recommendation function
def recommend_products(product_code, top_n=5):

    product_code = str(product_code)

    recommendations = pairs[
        (pairs["Product_1"] == product_code) |
        (pairs["Product_2"] == product_code)
    ].copy()

    recommendations["Recommended_Product"] = recommendations.apply(
        lambda row: (
            row["Product_2"]
            if row["Product_1"] == product_code
            else row["Product_1"]
        ),
        axis=1
    )

    recommendations = recommendations.sort_values(
        by="Invoices_Together",
        ascending=False
    )

    print(f"\nRecommendations for Product {product_code}:")

    if recommendations.empty:
        print("No recommendations found!")
    else:
        print(
            recommendations[
                ["Recommended_Product", "Invoices_Together"]
            ].head(top_n).to_string(index=False)
        )

# Step 15: Test recommendation function
recommend_products("22386")

print("\nProduct recommendation system completed successfully!")
