# E-commerce Intelligence Dashboard

### Customer Analysis and Predictive Analytics Platform

## 1. Project Overview

The E-commerce Intelligence Dashboard is a data analytics and machine learning project developed using Python.

The platform analyzes historical e-commerce transaction data to understand customer purchasing behaviour, monitor sales performance, identify valuable products, predict customer churn and generate product recommendations.

It provides an interactive dashboard built using Streamlit, with SQLite database integration, to explore business insights.

## 2. Project Objectives

- Analyze customer purchasing behaviour.
- Identify valuable customer segments.
- Predict potential customer churn.
- Analyze monthly sales performance.
- Forecast future sales using a moving average.
- Identify top-selling and high-revenue products.
- Recommend products frequently purchased together.
- Provide interactive business analytics and downloadable reports.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |
| SQLite | Transaction data storage |
| Jupyter Notebook | Model development |
| Google Colab | Cloud-based model training |
| Git and GitHub | Version control and project hosting |

## 4. Dataset

**Dataset:** UCI Online Retail Dataset

The dataset contains historical online retail transactions with information such as:

- Invoice Number
- Stock Code
- Product Description
- Quantity
- Invoice Date
- Unit Price
- Customer ID
- Country

Original dataset size: 541,909 records.

After data cleaning: 392,692 records.

The project uses historical transaction data rather than live e-commerce data.

## 5. Project Features

### 5.1 Data Cleaning and Exploratory Data Analysis

- Removed duplicate transactions.
- Excluded cancelled invoices.
- Removed invalid quantities and prices.
- Handled missing customer and product information.
- Analyzed revenue, customers, products and countries.

### 5.2 Customer Segmentation

Implemented rule-based RFM analysis using:

- Recency
- Frequency
- Monetary Value

Created customer segments such as Champions, Loyal Customers, Big Spenders and At Risk Customers.

### 5.3 Customer Clustering

Implemented K-Means clustering to group customers based on their purchasing behaviour.

Created three customer clusters using standardized RFM features.

### 5.4 Customer Churn Prediction

Developed a baseline Random Forest classification model.

Customer churn was operationally defined as no purchase during a future 90-day observation period.

The baseline model achieved approximately **62.46% accuracy** on its validation split.

### 5.5 Sales Forecasting

Implemented a three-month moving average forecasting approach to estimate future monthly revenue.

The forecasting analysis uses only 13 months of historical observations, so it is an educational baseline.

### 5.6 Product Analysis

Analyzed products based on:

- Total quantity sold.
- Total revenue generated.
- Monthly product sales.
- Top-performing products.

### 5.7 Product Recommendation System

Implemented a product recommendation approach using transaction-level product co-occurrence.

It identifies products frequently purchased together.

### 5.8 Interactive Streamlit Dashboard

The dashboard provides:

- Business performance KPIs.
- Country and date filters.
- Monthly sales analysis.
- Country-wise sales analysis.
- Customer analytics.
- Product performance charts.
- Interactive churn prediction.
- Sales forecasting.
- Product recommendations.
- Downloadable CSV reports.

### 5.9 SQLite Database Integration

- Stored cleaned transaction records in SQLite.
- Created a reusable database connection module.
- Integrated SQLite data into the Streamlit dashboard.
- Used SQL queries for customer and country-level analysis.

## 6. Project Structure

```text
Ecommerce_Predictive_Analytics/
│
├── dashboard/
│   └── app.py
│
├── data/
│   ├── raw/
│   └── processed/
│       └── cleaned_online_retail.csv
│
├── database/
│   ├── create_database.py
│   ├── database.py
│   └── ecommerce.db
│
├── models/
│   ├── churn_model.pkl
│   ├── churn_features.pkl
│   └── churn_predictor.py
│
├── notebooks/
│   ├── Ecommerce_KMeans_Clustering.ipynb
│   └── Ecommerce_Churn_Prediction.ipynb
│
├── reports/
│
├── src/
│   ├── check_dataset.py
│   ├── clean_data.py
│   ├── eda.py
│   ├── customer_segmentation.py
│   ├── kmeans_clustering.py
│   ├── churn_prediction.py
│   ├── sales_forecasting.py
│   ├── product_analysis.py
│   └── recommendation_system.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## 7. Installation and Execution

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the project folder

```bash
cd Ecommerce_Predictive_Analytics
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the environment on Windows

```bash
venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Run the Streamlit dashboard

```bash
python -m streamlit run dashboard/app.py
```

The dashboard will open in your web browser.

**Note:** Ensure that the required processed data, SQLite database and model files are available in their expected project folders before running the dashboard.

## 8. Model Limitations

- The churn target is derived from historical purchase behaviour and is not provided directly by the original dataset.
- The churn classifier is a baseline model and requires further validation.
- Sales forecasting uses only 13 monthly observations, so its predictions are not production-grade forecasts.
- Product recommendations are based on historical transaction co-occurrence, not a live recommendation engine.
- Customer segmentation uses rule-based RFM scoring, while K-Means performs unsupervised clustering.

## 9. Future Enhancements

- Improve churn prediction through additional model validation and tuning.
- Explore more advanced sales forecasting models.
- Add customer lifetime value analysis.
- Deploy the dashboard online.
- Integrate real-time e-commerce data.
- Enhance product recommendations with collaborative filtering.

## 10. Conclusion

The E-commerce Intelligence Dashboard demonstrates the application of data analytics, machine learning, SQL and interactive visualization to historical retail transaction data.

It combines customer segmentation, customer clustering, churn prediction, sales forecasting and product recommendation techniques into one analytical platform.