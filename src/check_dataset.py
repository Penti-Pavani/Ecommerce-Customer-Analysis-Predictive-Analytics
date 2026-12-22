
import pandas as pd

# Read the Excel dataset
data = pd.read_excel("data/raw/Online Retail.xlsx")

# Display first five records
print(data.head())

# Display dataset information
print(data.info())

# Display total rows and columns
print("Dataset shape:", data.shape)
