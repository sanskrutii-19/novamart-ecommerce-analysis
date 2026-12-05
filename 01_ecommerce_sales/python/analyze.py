from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "ecommerce_orders.csv"
OUT = ROOT / "data" / "processed"
OUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(RAW, parse_dates=["order_date"])
df = df.drop_duplicates(subset=["order_id"])
df = df[df["quantity"] > 0].copy()
df["sales"] = df["quantity"] * df["unit_price"] * (1 - df["discount_pct"])
df["cost"] = df["cost"].clip(lower=0)
df["profit"] = df["sales"] - df["cost"]
df["month"] = df["order_date"].dt.to_period("M").astype(str)

# Delivered orders are the basis for realized sales; other statuses remain available for quality analysis.
realized = df[df["order_status"] == "Delivered"].copy()
monthly = realized.groupby("month", as_index=False).agg(
    revenue=("sales", "sum"), profit=("profit", "sum"), orders=("order_id", "nunique")
)
monthly["profit_margin"] = monthly["profit"] / monthly["revenue"]
category = realized.groupby("category", as_index=False).agg(
    revenue=("sales", "sum"), profit=("profit", "sum"), units=("quantity", "sum")
)
region = realized.groupby("region", as_index=False).agg(
    revenue=("sales", "sum"), profit=("profit", "sum"), orders=("order_id", "nunique")
)
df.to_csv(OUT / "orders_clean.csv", index=False)
realized.to_csv(OUT / "orders_delivered.csv", index=False)
monthly.to_csv(OUT / "monthly_kpis.csv", index=False)
category.to_csv(OUT / "category_performance.csv", index=False)
region.to_csv(OUT / "region_performance.csv", index=False)

print("Rows:", len(df), "| Delivered orders:", len(realized))
print("Revenue:", round(realized["sales"].sum(), 2))
print("Profit:", round(realized["profit"].sum(), 2))
print("Profit margin:", round(realized["profit"].sum()/realized["sales"].sum()*100, 2), "%")
print("Power BI-ready files saved to:", OUT)
