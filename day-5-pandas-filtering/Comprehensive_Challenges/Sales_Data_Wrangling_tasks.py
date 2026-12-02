import numpy as np
import pandas as pd

"""
7.3 Sales Data Wrangling
Create a 20-row sales DataFrame: Date, Product, Region, Units, Price.
(a) Add Revenue = Units * Price.
(b) Filter: Revenue > 5000.
(c) Find the top 3 products by total revenue.
(d) Check for any missing values and handle them.
(e) Export to sales_clean.csv.
"""
np.random.seed(42)

dates = pd.date_range("2026-11-01", periods=20, freq="D")
products = np.random.choice(["Laptop", "Monitor", "Keyboard", "Mouse", "Headset"], size=20)
regions = np.random.choice(["North", "South", "East", "West"], size=20)
units = np.random.randint(1, 25, size=20).astype(float)
prices = np.random.choice([450.0, 1200.0, 2500.0, 8000.0, 45000.0], size=20)

# Introduce a couple of missing values to handle in step (d)
units[3] = np.nan
prices[10] = np.nan

df = pd.DataFrame({
    "Date": dates,
    "Product": products,
    "Region": regions,
    "Units": units,
    "Price": prices
})

# (d) Check for any missing values and handle them
print("Missing values before:
", df.isnull().sum())
df["Units"] = df["Units"].fillna(df["Units"].median())
df["Price"] = df["Price"].fillna(df.groupby("Product")["Price"].transform("median"))

# (a) Add Revenue = Units * Price
df["Revenue"] = df["Units"] * df["Price"]
print("
Sales DataFrame:
", df.head())

# (b) Filter: Revenue > 5000
high_rev = df[df["Revenue"] > 5000]
print("
Rows with Revenue > 5000:
", high_rev)

# (c) Find the top 3 products by total revenue
top_3 = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False).head(3)
print("
Top 3 products by total revenue:
", top_3)

# (e) Export to sales_clean.csv
df.to_csv("sales_clean.csv", index=False)
print("
Exported sales_clean.csv")
