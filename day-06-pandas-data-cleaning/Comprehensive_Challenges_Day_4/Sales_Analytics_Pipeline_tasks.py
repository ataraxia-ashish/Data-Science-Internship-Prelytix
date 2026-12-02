import numpy as np
import pandas as pd

"""
8.1 Sales Analytics Pipeline
Create a 50-row sales DataFrame: Date, Salesperson, Region, Product, Units, UnitPrice.
(a) Add Revenue = Units * UnitPrice.
(b) GroupBy Region -> total revenue, units sold, average deal size.
(c) Pivot: Region (rows) vs Product (cols) -> total revenue.
(d) Rank salespersons by total revenue.
(e) Export: clean CSV + Excel with 3 sheets (raw, summary, pivot).
"""
np.random.seed(42)

dates = pd.date_range("2026-10-01", periods=50, freq="D")
salespersons = np.random.choice(["Aarav", "Riya", "Kabir", "Mira", "Rohan"], size=50)
regions = np.random.choice(["North", "South", "East", "West"], size=50)
products = np.random.choice(["Laptop", "Monitor", "Keyboard", "Mouse"], size=50)
units = np.random.randint(1, 20, size=50)
prices = np.random.choice([500, 1500, 12000, 45000], size=50)

df = pd.DataFrame({
    "Date": dates,
    "Salesperson": salespersons,
    "Region": regions,
    "Product": products,
    "Units": units,
    "UnitPrice": prices
})

# (a) Add Revenue = Units * UnitPrice
df["Revenue"] = df["Units"] * df["UnitPrice"]
print("Sales DataFrame (first 5 rows):\n", df.head())

# (b) GroupBy Region -> total revenue, units sold, average deal size
summary = df.groupby("Region", as_index=False).agg(
    total_revenue=("Revenue", "sum"),
    units_sold=("Units", "sum"),
    avg_deal_size=("Revenue", "mean")
)
summary["avg_deal_size"] = summary["avg_deal_size"].round(2)
print("\nRegion Summary:\n", summary)

# (c) Pivot: Region (rows) vs Product (cols) -> total revenue
pivot = pd.pivot_table(
    df,
    values="Revenue",
    index="Region",
    columns="Product",
    aggfunc="sum",
    fill_value=0
)
print("\nRegion vs Product Revenue Pivot:\n", pivot)

# (d) Rank salespersons by total revenue
sp_rank = df.groupby("Salesperson", as_index=False)["Revenue"].sum()
sp_rank["Rank"] = sp_rank["Revenue"].rank(ascending=False, method="dense").astype(int)
sp_rank = sp_rank.sort_values(by="Rank")
print("\nSalesperson Ranking:\n", sp_rank)

# (e) Export: clean CSV + Excel with 3 sheets (raw, summary, pivot)
df.to_csv("sales_clean.csv", index=False)

with pd.ExcelWriter("sales_analytics.xlsx", engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="raw", index=False)
    summary.to_excel(writer, sheet_name="summary", index=False)
    pivot.to_excel(writer, sheet_name="pivot")

print("\nSaved sales_clean.csv and sales_analytics.xlsx")
