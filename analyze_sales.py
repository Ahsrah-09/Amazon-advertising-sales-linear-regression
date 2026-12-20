"""Corrected analysis of the Amazon India sales data.

Usage:  python analyze_sales.py "Amazon Sale Report.csv"

Differences from the notebook:
  * cancelled orders are excluded from sales, quantity and revenue
  * missing amounts are NOT filled with the median (cancelled orders have no revenue)
  * Amount is not capped (high-priced Set products are real sales, not errors)
  * city names are upper-cased so "Hyderabad" and "HYDERABAD" are one city
"""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "Amazon Sale Report.csv"
df = pd.read_csv(path, encoding="latin1", low_memory=False)
df = df.drop(columns=["Unnamed: 22"], errors="ignore")
df = df.rename(columns={"Sales Channel ": "Sales_channel", "ship-city": "ship_city"})

print("Rows:", len(df), "| cancelled:", f"{(df.Status == 'Cancelled').mean():.1%}")
sales = df[df.Status != "Cancelled"].copy()
sales["ship_city"] = sales["ship_city"].str.upper().str.strip()

print("\nUnits sold by category (non-cancelled)")
print(sales.groupby("Category").Qty.sum().sort_values(ascending=False))

print("\nTop 10 SKUs by units")
print(sales.groupby("SKU").Qty.sum().sort_values(ascending=False).head(10))

print("\nTop 10 SKUs by revenue")
print(sales.groupby("SKU").Amount.sum().sort_values(ascending=False).head(10).round(0))

print("\nTop 10 cities by revenue")
print(sales.groupby("ship_city").Amount.sum().sort_values(ascending=False).head(10).round(0))

print("\nCancellation rate by fulfilment")
print((df.assign(c=df.Status == "Cancelled").groupby("Fulfilment").c.mean() * 100).round(1))
print("\nTotal revenue (non-cancelled):", round(sales.Amount.sum()))
