"""Stage 4 & 5: Data Cleaning and Transformation for NYC Property Sales."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = ROOT / "dataset" / "nyc-rolling-sales.csv"
CLEAN_PATH = ROOT / "dataset" / "nyc-rolling-sales_cleaned.csv"
TRANS_PATH = ROOT / "dataset" / "nyc-rolling-sales_transformed.csv"

BOROUGH_MAP = {
    1: "Manhattan",
    2: "Bronx",
    3: "Brooklyn",
    4: "Queens",
    5: "Staten Island",
}

TAX_CLASS_MAP = {
    1: "Tax Class 1 (1-3 Unit Residential)",
    2: "Tax Class 2 (Multifamily / Condo / Co-op)",
    3: "Tax Class 3 (Utility Property)",
    4: "Tax Class 4 (Commercial / Industrial)",
}


def map_property_group(cat: str) -> str:
    c = str(cat).upper()
    if "ONE FAMILY" in c or "TWO FAMILY" in c or "THREE FAMILY" in c or "TAX CLASS 1 CONDOS" in c:
        return "1-3 Family & Small Res."
    if "CONDO" in c and ("APARTMENT" in c or "2-10 UNIT" in c):
        return "Condo Apartments"
    if "COOP" in c:
        return "Co-op Apartments"
    if "RENTALS" in c:
        return "Multifamily Rentals"
    if any(k in c for k in ["OFFICE", "STORE", "COMMERCIAL", "INDUSTRIAL", "FACTORIES", "WAREHOUSES", "HOTELS", "GARAGES", "THEATRES", "HOSPITAL", "EDUCATIONAL", "RELIGIOUS", "ASYLUMS", "OUTDOOR"]):
        return "Commercial & Institutional"
    if "VACANT LAND" in c:
        return "Vacant Land"
    return "Other / Special"


def map_price_tier(price: float) -> str:
    if pd.isna(price) or price < 10000:
        return "Non-Market / Unpriced"
    if price < 500_000:
        return "< $500K"
    if price < 1_000_000:
        return "$500K - < $1M"
    if price < 5_000_000:
        return "$1M - < $5M"
    return ">= $5M"


def map_building_era(yb: float) -> str:
    if pd.isna(yb):
        return "Unknown"
    if yb < 1920:
        return "Pre-1920"
    if yb < 1950:
        return "1920-1949"
    if yb < 1980:
        return "1950-1979"
    if yb < 2000:
        return "1980-1999"
    return "2000-2017"


def main() -> None:
    raw = pd.read_csv(RAW_PATH, low_memory=False)
    n_raw = len(raw)

    # Stage 4: Cleaning
    df = raw.copy()
    # Rename source index and drop 100% empty EASE-MENT
    df = df.rename(columns={"Unnamed: 0": "source_row_index"})
    if "EASE-MENT" in df.columns:
        df = df.drop(columns=["EASE-MENT"])

    # Trim string columns and normalize internal whitespace
    str_cols = df.select_dtypes(include=["object", "string"]).columns.tolist()
    for col in str_cols:
        df[col] = df[col].fillna("").astype(str).str.strip().str.replace(r"\s+", " ", regex=True)

    # Deduplicate exact transaction records (excluding source_row_index)
    dedup_cols = [c for c in df.columns if c != "source_row_index"]
    n_before_dedup = len(df)
    df = df.drop_duplicates(subset=dedup_cols, keep="first").reset_index(drop=True)
    n_after_dedup = len(df)
    n_dups_removed = n_before_dedup - n_after_dedup

    # Parse numeric fields where "-" represents missing
    for col in ["SALE PRICE", "LAND SQUARE FEET", "GROSS SQUARE FEET"]:
        df[col] = pd.to_numeric(df[col].replace({"-": np.nan, "": np.nan}), errors="coerce")

    # Standardize column names to snake_case
    rename_map = {
        "BOROUGH": "borough_code",
        "NEIGHBORHOOD": "neighborhood",
        "BUILDING CLASS CATEGORY": "building_class_category",
        "TAX CLASS AT PRESENT": "tax_class_at_present",
        "BLOCK": "block",
        "LOT": "lot",
        "BUILDING CLASS AT PRESENT": "building_class_at_present",
        "ADDRESS": "address",
        "APARTMENT NUMBER": "apartment_number",
        "ZIP CODE": "zip_code",
        "RESIDENTIAL UNITS": "residential_units",
        "COMMERCIAL UNITS": "commercial_units",
        "TOTAL UNITS": "total_units",
        "LAND SQUARE FEET": "land_sqft",
        "GROSS SQUARE FEET": "gross_sqft",
        "YEAR BUILT": "year_built",
        "TAX CLASS AT TIME OF SALE": "tax_class_at_sale",
        "BUILDING CLASS AT TIME OF SALE": "building_class_at_sale",
        "SALE PRICE": "sale_price",
        "SALE DATE": "sale_date",
    }
    df = df.rename(columns=rename_map)

    # Clean invalid placeholders
    df["zip_code"] = df["zip_code"].replace(0, np.nan).astype("Int64")
    df["year_built"] = df["year_built"].replace({0: np.nan, 1111: np.nan}).astype("Int64")
    df["land_sqft"] = df["land_sqft"].replace(0, np.nan)
    df["gross_sqft"] = df["gross_sqft"].replace(0, np.nan)
    df["tax_class_at_present"] = df["tax_class_at_present"].replace("", np.nan)
    df["building_class_at_present"] = df["building_class_at_present"].replace("", np.nan)
    df["apartment_number"] = df["apartment_number"].replace("", np.nan)

    # Parse sale_date to YYYY-MM-DD
    sale_dt = pd.to_datetime(df["sale_date"], errors="raise")
    df["sale_date"] = sale_dt.dt.strftime("%Y-%m-%d")

    # Add surrogate key
    df.insert(0, "record_id", np.arange(1, len(df) + 1))

    # Save cleaned dataset
    df.to_csv(CLEAN_PATH, index=False)

    # Stage 5: Transformation & Feature Engineering
    tf = df.copy()
    tf["borough_name"] = tf["borough_code"].map(BOROUGH_MAP)
    tf["tax_class_desc"] = tf["tax_class_at_sale"].map(TAX_CLASS_MAP)
    tf["bbl"] = (
        tf["borough_code"].astype(str)
        + "-"
        + tf["block"].astype(str).str.zfill(5)
        + "-"
        + tf["lot"].astype(str).str.zfill(4)
    )

    # Time attributes
    tf["sale_year"] = sale_dt.dt.year
    tf["sale_month_num"] = sale_dt.dt.month
    tf["sale_month"] = sale_dt.dt.strftime("%Y-%m")
    tf["sale_month_label"] = sale_dt.dt.strftime("%b %Y")
    tf["sale_quarter"] = sale_dt.dt.year.astype(str) + " Q" + sale_dt.dt.quarter.astype(str)
    tf["sale_day_of_week"] = sale_dt.dt.day_name()

    # Price segmentation (crucial for NYC rolling sales validity)
    tf["price_status"] = np.where(
        tf["sale_price"].isna() | (tf["sale_price"] == 0),
        "Non-Monetary / Unpriced",
        np.where(tf["sale_price"] < 10_000, "Nominal Transfer (< $10K)", "Valid Market Sale (>= $10K)"),
    )
    tf["is_valid_market_sale"] = (tf["price_status"] == "Valid Market Sale (>= $10K)").astype(int)
    tf["market_sale_price"] = np.where(tf["is_valid_market_sale"] == 1, tf["sale_price"], np.nan)

    # Property grouping & price tier
    tf["property_group"] = tf["building_class_category"].apply(map_property_group)
    tf["price_tier"] = tf["sale_price"].apply(map_price_tier)

    # Valuation & physical features (exclude Co-op Apartments where gross_sqft reflects entire building, not individual unit)
    tf["price_per_gross_sqft"] = np.where(
        (tf["is_valid_market_sale"] == 1) & (tf["gross_sqft"] > 0) & (tf["property_group"] != "Co-op Apartments"),
        np.round(tf["sale_price"] / tf["gross_sqft"], 2),
        np.nan,
    )
    tf["building_age_at_2017"] = np.where(
        tf["year_built"].notna(),
        2017 - tf["year_built"].astype("float"),
        np.nan,
    )
    tf["building_era"] = tf["year_built"].apply(map_building_era)

    unit_sum = tf["residential_units"] + tf["commercial_units"]
    tf["unit_consistency"] = np.where(
        tf["total_units"] == unit_sum,
        "Consistent",
        np.where((unit_sum == 0) & (tf["total_units"] == 1), "Single-Unit Condo/Commercial", "Unit Sum Mismatch"),
    )

    tf.to_csv(TRANS_PATH, index=False)

    print(f"Raw rows: {n_raw:,}")
    print(f"Duplicates removed: {n_dups_removed:,}")
    print(f"Cleaned rows: {len(df):,}")
    print(f"Transformed columns: {len(tf.columns)}")
    print("\nPrice status counts:")
    print(tf["price_status"].value_counts().to_string())
    print("\nValid Market Sale summary:")
    vms = tf[tf["is_valid_market_sale"] == 1]
    print(f"Valid market count: {len(vms):,} ({len(vms)/len(tf)*100:.2f}%)")
    print(f"Total market volume: ${vms['market_sale_price'].sum():,.0f}")
    print(f"Median market price: ${vms['market_sale_price'].median():,.0f}")
    print(f"Mean market price: ${vms['market_sale_price'].mean():,.2f}")
    print(f"Valid price/gross_sqft count: {vms['price_per_gross_sqft'].notna().sum():,}")
    print(f"Median price/gross_sqft: ${vms['price_per_gross_sqft'].median():,.2f}")


if __name__ == "__main__":
    main()
