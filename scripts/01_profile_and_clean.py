"""Stage 2-3: Comprehensive profiling of NYC Property Sales dataset."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = ROOT / "dataset" / "nyc-rolling-sales.csv"

df = pd.read_csv(RAW_PATH, low_memory=False)

print(f"Rows: {len(df):,}, Columns: {len(df.columns)}")
print("\n--- Column Missing / Blank / Dash / Zero Summary ---")
for col in df.columns:
    s = df[col]
    na_cnt = s.isna().sum()
    if pd.api.types.is_object_dtype(s) or pd.api.types.is_string_dtype(s):
        st = s.astype(str).str.strip()
        blank_cnt = (st == "").sum()
        dash_cnt = (st == "-").sum()
        num = pd.to_numeric(st, errors="coerce")
        zero_cnt = (num == 0).sum()
        neg_cnt = (num < 0).sum()
        print(f"{col:32s} | dtype={str(s.dtype):8s} | nunique={s.nunique(dropna=True):6d} | na={na_cnt:5d} | blank={blank_cnt:5d} | dash={dash_cnt:5d} | zero={zero_cnt:5d} | neg={neg_cnt:5d}")
    else:
        zero_cnt = (s == 0).sum()
        neg_cnt = (s < 0).sum()
        print(f"{col:32s} | dtype={str(s.dtype):8s} | nunique={s.nunique(dropna=True):6d} | na={na_cnt:5d} | min={s.min()} | max={s.max()} | zero={zero_cnt:5d} | neg={neg_cnt:5d}")

# Duplicate checks
dup_all = df.duplicated().sum()
cols_no_idx = [c for c in df.columns if c != "Unnamed: 0"]
dup_no_idx = df.duplicated(subset=cols_no_idx).sum()
dup_tx_key = df.duplicated(subset=["BOROUGH", "BLOCK", "LOT", "APARTMENT NUMBER", "SALE DATE", "SALE PRICE"]).sum()
print(f"\nDuplicates (all cols): {dup_all}")
print(f"Duplicates (excl. Unnamed: 0): {dup_no_idx}")
print(f"Duplicates (BBL+Apt+SaleDate+SalePrice): {dup_tx_key}")

# Check Unnamed: 0
print(f"\nUnnamed: 0 min={df['Unnamed: 0'].min()}, max={df['Unnamed: 0'].max()}, is_monotonic={df['Unnamed: 0'].is_monotonic_increasing}")

# Parse numeric columns
for col in ["SALE PRICE", "LAND SQUARE FEET", "GROSS SQUARE FEET"]:
    df[col + "_NUM"] = pd.to_numeric(df[col].astype(str).str.strip(), errors="coerce")

sp = df["SALE PRICE_NUM"]
print("\n--- SALE PRICE Breakdown ---")
print(f"NaN (dash/non-numeric): {sp.isna().sum():,}")
print(f"== 0: {(sp == 0).sum():,}")
print(f"1 to 999: {((sp > 0) & (sp < 1000)).sum():,}")
print(f"1,000 to 9,999: {((sp >= 1000) & (sp < 10000)).sum():,}")
print(f"10,000 to 99,999: {((sp >= 10000) & (sp < 100000)).sum():,}")
print(f">= 10,000 (Arm's-length candidate): {(sp >= 10000).sum():,}")
print(f"> 0 (All positive): {(sp > 0).sum():,}")
print(f"Max SALE PRICE: {sp.max():,.0f}")
print("Top 10 SALE PRICE:")
print(df.nlargest(10, "SALE PRICE_NUM")[["BOROUGH", "NEIGHBORHOOD", "BUILDING CLASS CATEGORY", "ADDRESS", "TOTAL UNITS", "GROSS SQUARE FEET_NUM", "SALE PRICE_NUM", "SALE DATE"]].to_string())

# Sale Date monthly counts
df["SALE_DATE_DT"] = pd.to_datetime(df["SALE DATE"], errors="coerce")
print(f"\nInvalid SALE DATE: {df['SALE_DATE_DT'].isna().sum()}")
df["YEAR_MONTH"] = df["SALE_DATE_DT"].dt.to_period("M").astype(str)
print("\n--- Monthly Transaction Counts ---")
monthly = df.groupby("YEAR_MONTH").agg(
    total_records=("SALE PRICE_NUM", "size"),
    positive_price=("SALE PRICE_NUM", lambda x: (x > 0).sum()),
    arms_length_10k=("SALE PRICE_NUM", lambda x: (x >= 10000).sum()),
    zero_price=("SALE PRICE_NUM", lambda x: (x == 0).sum()),
    missing_price=("SALE PRICE_NUM", lambda x: x.isna().sum()),
)
print(monthly.to_string())

# Year built checks
yb = df["YEAR BUILT"]
print("\n--- YEAR BUILT ---")
print(f"== 0: {(yb == 0).sum():,}, < 1700 (>0): {((yb > 0) & (yb < 1700)).sum():,}, > 2017: {(yb > 2017).sum():,}")
print(f"Valid (1700-2017) min={yb[(yb>=1700)&(yb<=2017)].min()}, max={yb[(yb>=1700)&(yb<=2017)].max()}")

# Building Class Category top 15
print("\n--- Top 15 BUILDING CLASS CATEGORY ---")
print(df["BUILDING CLASS CATEGORY"].str.strip().value_counts().head(15).to_string())

# Tax Class
print("\n--- TAX CLASS AT PRESENT vs AT TIME OF SALE ---")
print(df["TAX CLASS AT PRESENT"].astype(str).str.strip().value_counts(dropna=False).to_string())
print(df["TAX CLASS AT TIME OF SALE"].value_counts(dropna=False).to_string())
