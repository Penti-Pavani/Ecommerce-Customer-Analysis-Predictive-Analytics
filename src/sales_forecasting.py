
import pandas as pd

# Load cleaned dataset
data = pd.read_csv("data/processed/cleaned_online_retail.csv")

# Convert InvoiceDate into datetime format
data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"])

# Calculate revenue
data["Revenue"] = data["Quantity"] * data["UnitPrice"]

print("Dataset loaded successfully!")
print(data.head())

# Extract month and year
data["Month"] = data["InvoiceDate"].dt.to_period("M")

# Calculate monthly revenue
monthly_sales = data.groupby("Month")["Revenue"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

print("\nTotal months:", len(monthly_sales))

import matplotlib.pyplot as plt

# Convert monthly sales index to strings
months = monthly_sales.index.astype(str)

# Create sales graph
plt.figure(figsize=(10, 5))

plt.plot(
    months,
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly E-commerce Sales")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()

# Save graph
plt.savefig("reports/monthly_sales_forecast.png")

plt.show()

print("Monthly sales graph saved successfully!")
print("\nTotal months:", len(monthly_sales))
# 3-month moving average forecasting

forecast = monthly_sales.rolling(window=3).mean()

print("\n3-Month Moving Average:")
print(forecast)

# Predict sales for the next month
next_month_forecast = monthly_sales.tail(3).mean()

print("\nPredicted Sales for Next Month:")
print(round(next_month_forecast, 2))
# Save moving average results
forecast.to_csv("reports/moving_average_forecast.csv")

# Save next month prediction
next_month_result = pd.DataFrame({
    "Forecast_Month": ["2012-01"],
    "Predicted_Revenue": [next_month_forecast]
})

next_month_result.to_csv(
    "reports/next_month_sales_prediction.csv",
    index=False
)

print("\nForecast reports saved successfully!")
# Evaluate forecasting using MAE

actual_values = monthly_sales.iloc[3:].values

predicted_values = (
    monthly_sales.shift(1)
    .rolling(window=3)
    .mean()
    .iloc[3:]
    .values
)

mae = sum(
    abs(actual - predicted)
    for actual, predicted in zip(actual_values, predicted_values)
) / len(actual_values)

print("\nForecast Evaluation:")
print("Mean Absolute Error (MAE):", round(mae, 2))