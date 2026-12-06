"""
SWYNEX Final Data Analytics Project
Retail Revenue, Discount Leakage & Margin Optimization Case Study
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Load Raw Dataset
raw_df = pd.read_csv("raw_retail_orders.csv")
print(f"Raw dataset shape: {raw_df.shape}")

# 2. Data Cleaning Pipeline
# Step 1: Remove duplicate order IDs
df = raw_df.drop_duplicates(subset=["order_id"], keep="first").copy()

# Step 2: Quarantine negative quantities and corrupted price outliers
df = df[(df["quantity"] > 0) & (df["unit_price"] <= 2000)]

# Step 3: Impute missing values
df["discount_pct"] = df["discount_pct"].fillna(0)
df["customer_segment"] = df["customer_segment"].fillna(df["customer_segment"].mode()[0])
df["shipping_cost"] = df["shipping_cost"].fillna(df["shipping_cost"].median())

# Step 4: Standardize dates and string casing
df["order_date"] = pd.to_datetime(df["order_date"], dayfirst=True, format="mixed")
df["region"] = df["region"].str.strip().str.title()
df["month"] = df["order_date"].dt.to_period("M").astype(str)
df["quarter"] = "Q" + df["order_date"].dt.quarter.astype(str)

# Step 5: Feature engineering
margin_map = {
    "Electronics": 0.31,
    "Home & Office": 0.35,
    "Apparel": 0.45,
    "Accessories": 0.50,
}
df["gross_sales"] = (df["quantity"] * df["unit_price"]).round(2)
df["net_revenue"] = (df["gross_sales"] * (1 - df["discount_pct"] / 100)).round(2)
df["cogs"] = (df["gross_sales"] * (1 - df["category"].map(margin_map))).round(2)
df["return_loss"] = np.where(df["returned"], df["net_revenue"] * 0.65, 0.0)
df["profit"] = (df["net_revenue"] - df["cogs"] - df["shipping_cost"] - df["return_loss"]).round(2)
df["margin_pct"] = np.where(df["net_revenue"] > 0, (df["profit"] / df["net_revenue"]) * 100, 0)

# Save cleaned dataset
df.to_csv("cleaned_retail_orders.csv", index=False)
print(f"Cleaned dataset shape: {df.shape}")

# 3. Exploratory Analysis Summary
print("\n--- KPI Summary ---")
print(f"Total Net Revenue: ${df['net_revenue'].sum():,.2f}")
print(f"Total Net Profit:  ${df['profit'].sum():,.2f}")
print(f"Overall Margin %:  {(df['profit'].sum() / df['net_revenue'].sum()) * 100:.2f}%")
print(f"Return Rate %:     {df['returned'].mean() * 100:.2f}%")

print("\n--- Regional Performance ---")
region_summary = df.groupby("region").agg(
    orders=("order_id", "count"),
    net_revenue=("net_revenue", "sum"),
    profit=("profit", "sum"),
    avg_discount=("discount_pct", "mean"),
    return_rate=("returned", "mean")
).round(2)
print(region_summary)

# 4. Visualization: Revenue & Profit by Region
fig, ax = plt.subplots(figsize=(9, 5))
region_summary[["net_revenue", "profit"]].plot(kind="bar", ax=ax, color=["#2563EB", "#16A34A"])
ax.set_title("Net Revenue vs Profit by Region (FY 2025)")
ax.set_ylabel("USD ($)")
ax.set_xlabel("Region")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("regional_revenue_profit.png", dpi=150)
print("\nSaved chart to regional_revenue_profit.png")
