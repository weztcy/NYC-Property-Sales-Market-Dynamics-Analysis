"""Stage 6 & 7: Exploratory Data Analysis and Statistical Analysis for NYC Property Sales."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parent.parent
TRANS_PATH = ROOT / "dataset" / "nyc-rolling-sales_transformed.csv"

df = pd.read_csv(TRANS_PATH, low_memory=False)
vms = df[df["is_valid_market_sale"] == 1].copy()

print("=== 1. OVERALL KPI SUMMARY ===")
print(f"Total Cleaned Transactions: {len(df):,}")
print(f"Valid Market Sales (>= $10K): {len(vms):,} ({len(vms)/len(df)*100:.2f}%)")
print(f"Non-Monetary / Unpriced: {(df['price_status']=='Non-Monetary / Unpriced').sum():,} ({(df['price_status']=='Non-Monetary / Unpriced').mean()*100:.2f}%)")
print(f"Nominal Transfers (< $10K): {(df['price_status']=='Nominal Transfer (< $10K)').sum():,} ({(df['price_status']=='Nominal Transfer (< $10K)').mean()*100:.2f}%)")
print(f"Total Market Sales Volume: ${vms['market_sale_price'].sum():,.0f}")
print(f"Median Sale Price: ${vms['market_sale_price'].median():,.0f}")
print(f"Mean Sale Price: ${vms['market_sale_price'].mean():,.2f}")
print(f"IQR Sale Price: P25=${vms['market_sale_price'].quantile(0.25):,.0f}, P75=${vms['market_sale_price'].quantile(0.75):,.0f}, P90=${vms['market_sale_price'].quantile(0.90):,.0f}, P99=${vms['market_sale_price'].quantile(0.99):,.0f}")
print(f"Skewness (market_sale_price): {vms['market_sale_price'].skew():.2f}")

ppsf = vms["price_per_gross_sqft"].dropna()
print(f"Valid Price/Gross SqFt rows: {len(ppsf):,}")
print(f"Median Price/Gross SqFt: ${ppsf.median():,.2f} | Mean: ${ppsf.mean():,.2f} | P25=${ppsf.quantile(0.25):,.2f} | P75=${ppsf.quantile(0.75):,.2f}")

print("\n=== 2. BOROUGH PERFORMANCE ===")
b_all = df.groupby("borough_name").agg(
    total_records=("record_id", "count"),
    valid_market_sales=("is_valid_market_sale", "sum"),
)
b_all["valid_rate_pct"] = (b_all["valid_market_sales"] / b_all["total_records"] * 100).round(2)

b_vms = vms.groupby("borough_name").agg(
    total_volume=("market_sale_price", "sum"),
    median_price=("market_sale_price", "median"),
    mean_price=("market_sale_price", "mean"),
    p25_price=("market_sale_price", lambda s: s.quantile(0.25)),
    p75_price=("market_sale_price", lambda s: s.quantile(0.75)),
    median_ppsf=("price_per_gross_sqft", "median"),
    valid_ppsf_cnt=("price_per_gross_sqft", lambda s: s.notna().sum()),
)
b_summary = b_all.join(b_vms)
b_summary["volume_share_pct"] = (b_summary["total_volume"] / b_summary["total_volume"].sum() * 100).round(2)
b_summary["count_share_pct"] = (b_summary["valid_market_sales"] / b_summary["valid_market_sales"].sum() * 100).round(2)
print(b_summary.sort_values("total_volume", ascending=False).to_string())

print("\n=== 3. MONTHLY TREND (2016-09 to 2017-08) ===")
m_all = df.groupby("sale_month").agg(
    total_records=("record_id", "count"),
    valid_sales=("is_valid_market_sale", "sum"),
)
m_vms = vms.groupby("sale_month").agg(
    total_volume=("market_sale_price", "sum"),
    median_price=("market_sale_price", "median"),
    mean_price=("market_sale_price", "mean"),
)
m_summary = m_all.join(m_vms)
print(m_summary.to_string())

print("\n=== 4. PROPERTY GROUP SEGMENTATION ===")
pg = vms.groupby("property_group").agg(
    valid_sales=("record_id", "count"),
    total_volume=("market_sale_price", "sum"),
    median_price=("market_sale_price", "median"),
    mean_price=("market_sale_price", "mean"),
    median_ppsf=("price_per_gross_sqft", "median"),
)
pg["count_share_pct"] = (pg["valid_sales"] / pg["valid_sales"].sum() * 100).round(2)
pg["volume_share_pct"] = (pg["total_volume"] / pg["total_volume"].sum() * 100).round(2)
print(pg.sort_values("total_volume", ascending=False).to_string())

print("\n=== 5. PRICE TIER DISTRIBUTION ===")
pt = vms.groupby("price_tier").agg(
    valid_sales=("record_id", "count"),
    total_volume=("market_sale_price", "sum"),
)
pt["count_share_pct"] = (pt["valid_sales"] / pt["valid_sales"].sum() * 100).round(2)
pt["volume_share_pct"] = (pt["total_volume"] / pt["total_volume"].sum() * 100).round(2)
print(pt.to_string())

print("\n=== 6. TOP 10 NEIGHBORHOODS BY TOTAL VOLUME (and Median Price with >= 50 sales) ===")
nb = vms.groupby(["borough_name", "neighborhood"]).agg(
    valid_sales=("record_id", "count"),
    total_volume=("market_sale_price", "sum"),
    median_price=("market_sale_price", "median"),
    mean_price=("market_sale_price", "mean"),
).reset_index()
print("Top 10 by Volume:")
print(nb.sort_values("total_volume", ascending=False).head(10).to_string(index=False))
print("\nTop 10 by Median Price (min 50 valid sales):")
print(nb[nb["valid_sales"] >= 50].sort_values("median_price", ascending=False).head(10).to_string(index=False))
print("\nTop 10 by Valid Sales Count:")
print(nb.sort_values("valid_sales", ascending=False).head(10).to_string(index=False))

print("\n=== 7. BUILDING ERA ANALYSIS ===")
era = vms.groupby("building_era").agg(
    valid_sales=("record_id", "count"),
    total_volume=("market_sale_price", "sum"),
    median_price=("market_sale_price", "median"),
    median_ppsf=("price_per_gross_sqft", "median"),
)
print(era.to_string())

print("\n=== 8. TAX CLASS AT TIME OF SALE ===")
tc = vms.groupby("tax_class_desc").agg(
    valid_sales=("record_id", "count"),
    total_volume=("market_sale_price", "sum"),
    median_price=("market_sale_price", "median"),
)
tc["volume_share_pct"] = (tc["total_volume"] / tc["total_volume"].sum() * 100).round(2)
print(tc.sort_values("total_volume", ascending=False).to_string())

print("\n=== 9. STATISTICAL TESTS & CORRELATIONS ===")
groups = [g["market_sale_price"].values for _, g in vms.groupby("borough_name")]
kw_stat, kw_p = stats.kruskal(*groups)
print(f"Kruskal-Wallis (Sale Price across 5 Boroughs): H={kw_stat:,.2f}, p={kw_p:.4e}")

groups_pg = [g["market_sale_price"].values for _, g in vms.groupby("property_group")]
kw_pg_stat, kw_pg_p = stats.kruskal(*groups_pg)
print(f"Kruskal-Wallis (Sale Price across Property Groups): H={kw_pg_stat:,.2f}, p={kw_pg_p:.4e}")

# Chi-square: Borough vs Price Status (Valid vs Non-Market)
ct = pd.crosstab(df["borough_name"], df["price_status"])
chi2, chi_p, dof, _ = stats.chi2_contingency(ct)
print(f"Chi-Square (Borough vs Price Status): chi2={chi2:,.2f}, dof={dof}, p={chi_p:.4e}")

# Spearman correlations on valid market sales with valid gross_sqft > 0 and year_built
sub_corr = vms.dropna(subset=["gross_sqft", "land_sqft", "building_age_at_2017"]).copy()
for col in ["gross_sqft", "land_sqft", "total_units", "residential_units", "commercial_units", "building_age_at_2017"]:
    s = vms[["market_sale_price", col]].dropna()
    rho, pval = stats.spearmanr(s["market_sale_price"], s[col])
    print(f"Spearman rho (market_sale_price vs {col}, n={len(s):,}): rho={rho:.4f}, p={pval:.4e}")

# Concentration / Pareto check
top1pct_cutoff = vms["market_sale_price"].quantile(0.99)
top1pct_share = vms[vms["market_sale_price"] >= top1pct_cutoff]["market_sale_price"].sum() / vms["market_sale_price"].sum() * 100
top10_sales_share = vms.nlargest(10, "market_sale_price")["market_sale_price"].sum() / vms["market_sale_price"].sum() * 100
print(f"\nPareto: Top 1% transactions (>= ${top1pct_cutoff:,.0f}) account for {top1pct_share:.2f}% of total volume.")
print(f"Top 10 single transactions account for {top10_sales_share:.2f}% of total volume.")
