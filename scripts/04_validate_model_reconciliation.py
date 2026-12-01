"""Validation & Reproducibility: Reconcile Power BI DAX Measures against Transformed Dataset."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
TRANS_PATH = ROOT / "dataset" / "nyc-rolling-sales_transformed.csv"

df = pd.read_csv(TRANS_PATH, low_memory=False)
vms = df[df["is_valid_market_sale"] == 1]

# Exact Python equivalents of _Measures.tmdl DAX formulas
measures = {
    "Total Transaksi Bersih": len(df),
    "Valid Market Sales": int((df["is_valid_market_sale"] == 1).sum()),
    "Rasio Penjualan Valid (%)": (df["is_valid_market_sale"] == 1).sum() / len(df),
    "Total Volume Pasar ($)": float(vms["market_sale_price"].sum()),
    "Total Volume Miliar ($)": float(vms["market_sale_price"].sum()) / 1e9,
    "Median Harga Pasar ($)": float(vms["market_sale_price"].median()),
    "Rata-Rata Harga Pasar ($)": float(vms["market_sale_price"].mean()),
    "Median Harga / Gross SqFt ($)": float(vms["price_per_gross_sqft"].dropna().median()),
}

print("=== DAX MEASURE RECONCILIATION BENCHMARK ===")
for k, v in measures.items():
    if "(%)" in k:
        print(f"{k:32s}: {v*100:.2f}%")
    elif "Miliar" in k:
        print(f"{k:32s}: ${v:.4f}B")
    elif "($)" in k:
        print(f"{k:32s}: ${v:,.2f}")
    else:
        print(f"{k:32s}: {v:,}")

# Reconcile sum of borough volumes == citywide total volume
b_vol = vms.groupby("borough_name")["market_sale_price"].sum().sum()
assert abs(b_vol - measures["Total Volume Pasar ($)"]) < 1e-6, "Borough volume mismatch!"
pg_vol = vms.groupby("property_group")["market_sale_price"].sum().sum()
assert abs(pg_vol - measures["Total Volume Pasar ($)"]) < 1e-6, "Property group volume mismatch!"
pt_vol = vms.groupby("price_tier")["market_sale_price"].sum().sum()
assert abs(pt_vol - measures["Total Volume Pasar ($)"]) < 1e-6, "Price tier volume mismatch!"
print("ALL RECONCILIATION CHECKS PASSED (Borough, Property Group, Price Tier sums match exact citywide volume).")
