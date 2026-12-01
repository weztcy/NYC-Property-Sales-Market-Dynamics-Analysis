# NYC Property Sales Market Dynamics Analysis

![Project Banner](screenshots/banner.webp)

![Project Type](https://img.shields.io/badge/Project_Type-Hybrid_Analytics-blue)
![Primary Language](https://img.shields.io/badge/Primary_Language-Python_%7C_DAX_%7C_M-blue)
![Analytics Tools](https://img.shields.io/badge/Analytics_Tools-Power_BI_%7C_SciPy-orange)
![Data Processing](https://img.shields.io/badge/Data_Processing-Pandas_%7C_NumPy_%7C_Power_Query-informational)
![Visualization Tools](https://img.shields.io/badge/Visualization_Tools-Power_BI_Charts_%7C_Canva-purple)
![Dashboard Platform](https://img.shields.io/badge/Dashboard_Platform-Power_BI_Desktop-red)
![Dataset Format](https://img.shields.io/badge/Dataset_Format-CSV-green)
![Project Status](https://img.shields.io/badge/Project_Status-Completed-success)
![Project Year](https://img.shields.io/badge/Project_Year-2026-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

## Project Overview

NYC Property Sales Market Dynamics Analysis investigates 12 months of New York City real estate transactions recorded by the NYC Department of Finance Rolling Sales archive (September 2016 through August 2017). Combining Python data engineering and non-parametric statistical testing with a Star Schema semantic model and dark-mode executive dashboard in Power BI, the project separates genuine arm's-length market sales from non-monetary deed transfers to deliver reliable valuation benchmarks, borough-level capital versus liquidity profiling, Pareto price-tier concentration metrics, and actionable market recommendations.

## Business Understanding

Real estate investors, valuation analysts, and commercial or residential brokerage teams evaluating raw New York City property transfer records face severe metric distortion when non-monetary deeds and ultra-high-value institutional transactions are mixed without segmentation. Nearly one-third of recorded filings carry `$0` or `'-'` consideration values, while multi-billion-dollar commercial towers push the arithmetic mean far above typical residential prices.

- **Problem Statement:** Unfiltered rolling sales data biases average price metrics downward via non-monetary transfers while extreme right-skewness (`113.82`) masks true market liquidity across boroughs and asset classes.
- **Objective 1 — Market Signal Isolation:** Rigorously separate Valid Market Sales (`sale_price >= $10,000`) from non-monetary (`$0` / `'-'`) and nominal (`< $10,000`) deed transfers.
- **Objective 2 — Multi-Dimensional Benchmarking:** Quantify transaction volume, dollar capital, median price, and price per gross square foot across 5 boroughs, 254 neighborhoods, and 7 property groups.
- **Objective 3 — Seasonality & Concentration Analysis:** Track monthly transaction cadence and dollar peaks across the 12-month cycle while measuring Pareto concentration across price tiers.
- **Objective 4 — Executive Decision Enablement:** Deliver an interactive single-page Power BI dashboard and 15-slide executive presentation fully reconciled against reproducible Python audit scripts.

## Dataset & Data Sources

The primary source dataset comes from the NYC Department of Finance Rolling Sales records covering September 1, 2016 to August 31, 2017 across all five administrative boroughs. Three dataset layers are maintained in the repository to preserve raw lineage alongside cleaned and feature-engineered outputs.

| Dataset | Source | Period | Rows | Columns | Format |
|---|---|---|---|---|---|
| `nyc-rolling-sales.csv` | NYC Department of Finance Rolling Sales | 2016-09-01 to 2017-08-31 | 84,548 | 22 | CSV |
| `nyc-rolling-sales_cleaned.csv` | Python Cleaning Pipeline (`02_clean_and_transform.py`) | 2016-09-01 to 2017-08-31 | 83,772 | 22 | CSV |
| `nyc-rolling-sales_transformed.csv` | Python Feature Engineering (`02_clean_and_transform.py`) | 2016-09-01 to 2017-08-31 | 83,772 | 40 | CSV |

## Tech Stack

| Category | Technology | Purpose |
|---|---|---|
| Data Profiling & Cleaning | Python, Pandas, NumPy | Missingness profiling, whitespace normalization, deduplication, and type casting |
| Statistical Analysis | SciPy | Non-parametric Kruskal-Wallis H-tests, Chi-Square independence test, and Spearman rank correlations |
| Semantic Modeling & ETL | Power BI Desktop, Power Query M, TMDL | Star Schema design (`Fact_Property_Sales`, 3 dimensions, `_Measures` table) |
| Analytical Calculations | DAX | Market-filtered KPI measures, median/mean aggregations, and ALLSELECTED share calculations |
| Executive Visualization | Power BI Charts, DarkExecutiveTheme | Dark-mode 16:9 interactive executive dashboard with dynamic cross-filtering |
| Presentation Design | Canva, PowerPoint | 15-slide native executive presentation deck summarizing findings and strategy |

## Analytical Workflow

The project follows the standardized 10-stage Data Analytics workflow, with full technical documentation archived inside `reports/`.

| No. | Workflow | Status | Documentation |
|---|---|---|---|
| 1 | Business Understanding | Mandatory — Completed | [01. Business Understanding.md](reports/01.%20Business%20Understanding.md) |
| 2 | Data Understanding & Inspection | Mandatory — Completed | [02. Data Understanding.md](reports/02.%20Data%20Understanding.md) |
| 3 | Data Profiling & Quality Assessment | Mandatory — Completed | [03. Data Profiling & Quality Assessment.md](reports/03.%20Data%20Profiling%20%26%20Quality%20Assessment.md) |
| 4 | Data Cleaning | Conditional — Performed | [04. Data Cleaning.md](reports/04.%20Data%20Cleaning.md) |
| 5 | Data Transformation & Preparation | Conditional — Performed | [05. Data Transformation.md](reports/05.%20Data%20Transformation.md) |
| 6 | Exploratory Data Analysis (EDA) | Mandatory — Completed | [06. Exploratory Data Analysis.md](reports/06.%20Exploratory%20Data%20Analysis.md) |
| 7 | Statistical Analysis | Conditional — Performed | [07. Data Analysis.md](reports/07.%20Data%20Analysis.md) |
| 8 | Data Visualization | Mandatory — Completed | [08. Data Visualization.md](reports/08.%20Data%20Visualization.md) |
| 9 | Insight Generation & Interpretation | Mandatory — Completed | [09. Business Insights & Recommendations.md](reports/09.%20Business%20Insights%20%26%20Recommendations.md) |
| 10 | Reporting & Business Recommendation | Mandatory — Completed | [10. Data Analysis Presentation.md](reports/10.%20Data%20Analysis%20Presentation.md) |

## Data Cleaning

Systematic data cleaning was executed in [02_clean_and_transform.py](scripts/02_clean_and_transform.py) to eliminate export artifacts, standardize borough-specific missing-value conventions, and establish a unique surrogate key without discarding legitimate commercial outliers.

| Issue | Affected Columns | Treatment | Impact |
|---|---|---|---|
| 100% Empty Column | `EASE-MENT` | Dropped column from cleaned schema | Removed 1 non-informative column |
| Whitespace Inconsistency | All string columns | Trimmed leading/trailing spaces and collapsed multi-spaces | Prevented category fragmentation |
| Exact Duplicate Records | 21 business columns (excl. `Unnamed: 0`) | `drop_duplicates(keep='first')` after whitespace normalization | Removed 776 duplicate rows (84,548 → 83,772) |
| Non-Numeric Placeholder `'-'` | `SALE PRICE`, `LAND SQUARE FEET`, `GROSS SQUARE FEET` | Replaced `'-'` and `""` with `NaN` and cast to numeric | Unified Manhattan/Queens/SI `'-'` with Bronx/Brooklyn `0` |
| Invalid Zero & Year Placeholders | `ZIP CODE`, `YEAR BUILT`, `LAND SQUARE FEET`, `GROSS SQUARE FEET` | Converted `0` placeholders and `YEAR BUILT = 1111` to `NaN` | Eliminated synthetic zero/year bias |
| Missing Global Key | `Unnamed: 0` | Preserved as `source_row_index` and inserted `record_id` (`1..83,772`) | Guaranteed 100% unique row lineage |

1. Retain all ultra-high-value institutional transactions (up to `$2.21B` at 245 Park Avenue) rather than trimming outliers, as profiling confirmed they are legitimate NYC commercial deals.
2. Convert `sale_date` into standardized ISO `YYYY-MM-DD` strings across 364 active transaction dates (`2016-09-01` to `2017-08-31`).
3. Validate post-cleaning integrity with zero null dates, zero negative prices, and 83,772 unique `record_id` keys.

## Data Transformation & Preparation

Feature engineering expanded the cleaned 22-column dataset into a 40-column analytical table ([nyc-rolling-sales_transformed.csv](dataset/nyc-rolling-sales_transformed.csv)) and normalized it into a Power BI Star Schema semantic model.

| Derived Field | Logic / Formula | Distribution / Output | Analytical Purpose |
|---|---|---|---|
| `borough_name` | Mapped codes `1–5` to NYC borough names | Queens (26,542), Brooklyn (23,840), Manhattan (18,100), SI (8,296), Bronx (6,994) | Geographic grouping and filtering |
| `bbl` | `borough_code + "-" + zfill(block,5) + "-" + zfill(lot,4)` | Standard NYC parcel identifier | Spatial/tax lot identification |
| `price_status` & `is_valid_market_sale` | `>= $10K` Valid Market Sale (`1`); `< $10K` Nominal (`0`); `0`/`NaN` Non-Monetary (`0`) | 58,332 Valid (69.63%), 24,179 Non-Monetary (28.86%), 1,261 Nominal (1.51%) | Isolates arm's-length valuation metrics |
| `property_group` | Consolidated 47 `building_class_category` values into 7 groups | 1-3 Family, Co-op, Condo, Multifamily Rentals, Commercial, Vacant, Other | High-level asset class comparison |
| `price_tier` | `< $500K`, `$500K - < $1M`, `$1M - < $5M`, `>= $5M`, `Non-Market / Unpriced` | Measures Pareto capital concentration across price brackets | Retail vs. institutional segmentation |
| `price_per_gross_sqft` | `sale_price / gross_sqft` where valid, `gross_sqft > 0`, and non-Co-op | 28,292 valid rows; median `$350.88/SqFt` | Excludes Co-ops where gross SqFt reflects the entire building |

1. Built the Star Schema in TMDL with `Fact_Property_Sales` linked via Many-to-One single-direction relationships to `Dim_Borough`, `Dim_Date` (365 continuous days), and `Dim_Property_Group`.
2. Created centralized DAX measures in `_Measures` enforcing `is_valid_market_sale = 1` across volume, median, mean, and market-share calculations.
3. Reconciled all Power BI DAX measures against Python outputs to 100% precision using [04_validate_model_reconciliation.py](scripts/04_validate_model_reconciliation.py).

## Statistical Analysis

Due to extreme right-skewness in valid market sale prices (`skewness = 113.82`; mean `$1,528,232.72` vs. median `$640,000`), non-parametric hypothesis testing and rank correlation were executed in [03_eda_and_analysis.py](scripts/03_eda_and_analysis.py).

| Statistical Test / Metric | Variables Tested | Result | Statistical Conclusion |
|---|---|---|---|
| Kruskal-Wallis H-Test | `market_sale_price` across 5 boroughs (`n = 58,332`) | `H = 13,184.67`, `p < 1e-300` | Statistically significant price distribution disparity across NYC boroughs |
| Kruskal-Wallis H-Test | `market_sale_price` across 7 property groups (`n = 58,332`) | `H = 11,176.09`, `p < 1e-300` | Statistically significant valuation separation across property asset classes |
| Chi-Square Independence Test | `borough_name` × `price_status` (`n = 83,772`) | `chi2 = 1,190.13`, `df = 8`, `p = 1.30e-251` | Non-monetary transfer rates depend strongly on borough |
| Spearman Rank Correlation | `market_sale_price` vs. `gross_sqft` (`n = 28,335`) | `rho = 0.5329`, `p < 0.0001` | Moderate-strong positive rank association with building floor area |
| Spearman Rank Correlation | `market_sale_price` vs. `total_units` (`n = 58,332`) | `rho = 0.2531`, `p < 0.0001` | Weak-moderate positive rank association with total property units |

```python
groups = [g["market_sale_price"].values for _, g in vms.groupby("borough_name")]
kw_stat, kw_p = stats.kruskal(*groups)

ct = pd.crosstab(df["borough_name"], df["price_status"])
chi2, chi_p, dof, _ = stats.chi2_contingency(ct)

s = vms[["market_sale_price", "gross_sqft"]].dropna()
rho, pval = stats.spearmanr(s["market_sale_price"], s["gross_sqft"])
```

## Data Dictionary

Key analytical fields from `nyc-rolling-sales_transformed.csv` powering the semantic model and dashboard:

| Field | Type | Description |
|---|---|---|
| `record_id` | Integer | Surrogate primary key (`1` to `83,772`) assigned after deduplication |
| `borough_name` | String | Standardized NYC borough (`Manhattan`, `Bronx`, `Brooklyn`, `Queens`, `Staten Island`) |
| `neighborhood` | String | Local NYC neighborhood district (`254` unique neighborhoods) |
| `bbl` | String | Composite NYC Borough-Block-Lot parcel key (`B-BBBBB-LLLL`) |
| `property_group` | String | Consolidated 7-category asset classification (`Condo Apartments`, `1-3 Family & Small Res.`, etc.) |
| `price_status` | String | Market classification (`Valid Market Sale (>= $10K)`, `Non-Monetary / Unpriced`, `Nominal Transfer (< $10K)`) |
| `is_valid_market_sale` | Integer | Binary filter flag (`1` for valid arm's-length market sales, `0` otherwise) |
| `market_sale_price` | Float | Transaction value in USD for valid sales (`NULL` for non-market transfers) |
| `price_tier` | String | Five-tier price bracket capturing retail-to-institutional Pareto concentration |
| `price_per_gross_sqft` | Float | Price per gross square foot for valid non-Co-op sales with `gross_sqft > 0` |
| `building_era` | String | Construction period cohort (`Pre-1920` through `2000-2017` plus `Unknown`) |

## Dashboard

The single-page executive Power BI dashboard (`Market Dynamics Overview`) gives real estate executives, investors, and market analysts unified visibility into NYC transaction liquidity, capital concentration, borough disparities, monthly seasonality, and neighborhood rankings.

![NYC Property Sales Executive Dashboard](dashboard/exports/dashboard_power_bi_16x9.png)

Designed on a 16:9 dark-mode canvas (`DarkExecutiveTheme.json`), the layout places global slicers and five headline KPI cards along the top, followed by three primary comparative visuals (monthly volume vs. dollar trend, borough dollar volume, and borough median price) in the middle row, and four granular diagnostic panels (property group donut, Pareto price-tier comparison, neighborhood ranking table, and strategic takeaways) along the bottom.

**Key Performance Indicators (KPIs):**
- **Total Clean Transactions (`83,772`):** Total deduplicated rolling sales records across all five boroughs.
- **Valid Market Sales (`58,332` / `69.63%`):** Arm's-length transactions with `sale_price >= $10,000` eligible for valuation analysis.
- **Total Market Volume (`$89.14B`):** Aggregate dollar value (`$89,144,871,106`) across valid market sales.
- **Median Market Price (`$640,000`):** Primary non-parametric central price benchmark (IQR `$389,320 – $1,100,000`; Mean `$1,528,233`).
- **Median Price / Gross SqFt (`$350.88`):** Valuation per square foot computed across `28,292` valid non-Co-op properties with reported gross area.

**Interactive Features & Slicers:**
- **Borough Slicer (`Filter Borough`):** Dynamically filters all KPI cards, charts, and neighborhood tables across Manhattan, Brooklyn, Queens, Bronx, and Staten Island.
- **Property Group Slicer (`Kelompok Properti`):** Isolates specific asset classes such as Condo Apartments, Co-op Apartments, 1–3 Family dwellings, Multifamily Rentals, or Commercial & Institutional assets.
- **Price Status Slicer (`Status Harga`):** Toggles between Valid Market Sales, Non-Monetary / Unpriced transfers, and Nominal Transfers (`< $10K`).
- **Cross-Visual Filtering:** Clicking any bar, donut segment, month column, or neighborhood row interactively filters all companion visuals across the canvas.

**Deliverable & Live Access:**
- **Power BI Project File:** [NYC_Property_Sales_Market_Dynamics_Analysis.pbip](dashboard/power_bi/NYC_Property_Sales_Market_Dynamics_Analysis.pbip)
- **DAX Measures Definition:** [_Measures.tmdl](dashboard/power_bi/NYC_Property_Sales_Market_Dynamics_Analysis.SemanticModel/definition/tables/_Measures.tmdl)
- **Dashboard Theme:** [DarkExecutiveTheme.json](dashboard/power_bi/NYC_Property_Sales_Market_Dynamics_Analysis.Report/StaticResources/RegisteredResources/DarkExecutiveTheme.json)

## Data Visualizations

The analytical narrative and statistical findings are documented across 15 presentation slides exported as WebP visuals in `screenshots/`, progressing from executive framing and data quality remediation to borough asymmetry, Pareto concentration, and prioritized business recommendations.

### Slide 01 — Title & Project Framing

![Slide 01 — Title & Project Framing](screenshots/Slide%2001.webp)

The opening cover slide establishes the project identity (`NYC Property Sales Market Dynamics Analysis`), the analysis release year (`2026`), and authorship (`Yohanes Dimas Pratama | Data Analyst`). It sets a cohesive dark-mode visual language tailored for executive real estate stakeholders.

### Slide 02 — Executive Summary & Pareto Capital Split

![Slide 02 — Executive Summary & Pareto Capital Split](screenshots/Slide%2002.webp)

This summary slide pairs four headline KPI cards (`83,772` clean transactions, `58,332` valid market sales, `$89.14B` total market value, and `$640K` median price) with a Pareto donut chart highlighting that transactions of `$5M` or more represent just `4.06%` of deal count yet capture `46.82%` of total dollar value. Bottom annotations contrast the `$1.53M` mean against the `$350.88` median price per gross square foot and frame the core Queens-versus-Manhattan asymmetry.

### Slide 03 — Business Problem: Mixed Signals in Raw Rolling Sales

![Slide 03 — Business Problem: Mixed Signals in Raw Rolling Sales](screenshots/Slide%2003.webp)

The flow diagram illustrates why uncleaned NYC Rolling Sales data conflates genuine market transactions with `$0` and `'-'` non-monetary transfers (`~29%` of records). It explains how mixing these transfers alongside extreme right-skewness (`113.82`) distorts average-based retail valuations, requiring strict separation between liquidity metrics (volume and median) and capital concentration metrics.

### Slide 04 — Business Objectives & Five Analytical Questions

![Slide 04 — Business Objectives & Five Analytical Questions](screenshots/Slide%2004.webp)

This structural slide maps the four core project objectives on the left to the five guiding analytical questions (`Q1` through `Q5`) on the right. Together, they connect data validity auditing (`Q1`), borough comparisons (`Q2`), property group and tier segmentation (`Q3`), 12-month seasonality (`Q4`), and neighborhood and physical attribute drivers (`Q5`) into a coherent decision framework.

### Slide 05 — Dataset Overview & Scope

![Slide 05 — Dataset Overview & Scope](screenshots/Slide%2005.webp)

A five-tier scope breakdown details the raw source file (`nyc-rolling-sales.csv`), exact dimensions (`84,548` rows × `22` columns, `~13 MB`), temporal span (`01 Sep 2016 – 31 Aug 2017`), geographic breadth (`5` boroughs), and analytical granularity (`254` neighborhoods across `47` building class categories). This establishes full transparency on dataset boundaries before transformation.

### Slide 06 — Data Quality & Preparation Pipeline

![Slide 06 — Data Quality & Preparation Pipeline](screenshots/Slide%2006.webp)

Five sequential cards trace the critical data remediation decisions: dropping the 100%-empty `EASE-MENT` column, deduplicating `776` identical rows (`84,548 → 83,772`), harmonizing `'-'` and `0` unpriced conventions across boroughs, nullifying invalid `Year Built` values (`1111` and `0`), and excluding Co-op apartments from `$/Gross SqFt` calculations because reported square footage covers entire buildings rather than individual units.

### Slide 07 — Analytical Methodology & Star Schema Architecture

![Slide 07 — Analytical Methodology & Star Schema Architecture](screenshots/Slide%2007.webp)

The architecture diagram depicts the normalized Power BI Star Schema centering `Fact_Property_Sales` connected to `Dim_Borough`, `Dim_Date`, `Dim_Property_Group`, and `_Measures`. Beneath the schema, it specifies the non-parametric statistical toolkit (`Median`, `IQR`, `Kruskal-Wallis H`, `Chi-Square`, and `Spearman rho`) chosen to handle non-normal price distributions reliably.

### Slide 08 — Overall Performance Overview

![Slide 08 — Overall Performance Overview](screenshots/Slide%2008.webp)

Eight native KPI cards present the complete citywide transaction breakdown: `83,772` clean transactions partitioned into `58,332` Valid Market Sales (`69.63%`), `24,179` Non-Monetary transfers (`28.86%`), and `1,261` Nominal transfers under `$10K` (`1.51%`). The lower row quantifies total market volume (`$89.14B`), median price (`$640K`), interquartile range (`$389.3K–$1.10M`), and median price per gross square foot (`$350.88`).

### Slide 09 — Key Findings I: Borough Asymmetry (Liquidity vs. Capital)

![Slide 09 — Key Findings I: Borough Asymmetry (Liquidity vs. Capital)](screenshots/Slide%2009.webp)

Side-by-side horizontal bar charts contrast transaction volume against total dollar value across the five boroughs. Queens leads transaction liquidity (`18,045` valid sales, `30.93%`) with a `$500K` median price, whereas Manhattan dominates capital accumulation (`$48.08B`, `53.93%` of citywide value) at a `$1.18M` median price, a disparity statistically confirmed by Kruskal-Wallis testing (`H = 13,184.67`, `p < 0.0001`).

### Slide 10 — Key Findings II: Property Groups & Pareto Concentration

![Slide 10 — Key Findings II: Property Groups & Pareto Concentration](screenshots/Slide%2010.webp)

A comparative bar chart ranks the top dollar-generating property groups—led by Condo Apartments (`$23.71B`, `26.60%`), Commercial & Institutional (`$20.97B`, `23.52%`), and 1–3 Family & Small Residential (`$19.47B`, `21.84%`)—paired with the Pareto donut chart. The annotation highlights extreme top-end concentration, where the top `1%` of single transactions (`>= $14.07M`) account for `31.17%` of total citywide sales value.

### Slide 11 — Key Findings III: Monthly Seasonality, Neighborhoods & Physical Drivers

![Slide 11 — Key Findings III: Monthly Seasonality, Neighborhoods & Physical Drivers](screenshots/Slide%2011.webp)

An indexed dual-line chart tracks monthly sales count versus dollar volume from September 2016 to August 2017, illustrating that unit volume peaked in June 2017 (`5,902` sales) while dollar volume spiked in December 2016 (`$10.52B`) and May 2017 (`$9.87B`) due to mega-commercial closings. Summary cards spotlight `Midtown CBD` (`$4.06B`) as the top dollar neighborhood, `Flushing-North` (`2,159` sales) as the top volume neighborhood, and a moderate-strong Spearman correlation between `gross_sqft` and sale price (`rho = 0.5329`, descriptive association rather than causal).

### Slide 12 — Business Insights & Strategic Implications

![Slide 12 — Business Insights & Strategic Implications](screenshots/Slide%2012.webp)

Three thematic cards synthesize the analytical findings into operational implications: splitting market strategy into a Queens–Brooklyn retail/liquidity track versus a Manhattan institutional/capital track, enforcing `$0`/`'-'` filtering and Median/IQR reporting to prevent valuation bias, and interpreting monthly price shifts as asset-mix composition effects rather than macro causality.

### Slide 13 — Business Recommendations & Action Plan

![Slide 13 — Business Recommendations & Action Plan](screenshots/Slide%2013.webp)

Four prioritized action bars divide the roadmap into immediate `P1` governance actions and `P2` operational enhancements. Priority `P1` initiatives mandate standardizing Median/IQR metrics with the `>= $10K` valid-sale filter and separating Liquidity versus Capital go-to-market strategies, while `P2` initiatives align staffing to May–June residential and Q4 commercial peaks and enrich Condo/Co-op unit square-footage data.

### Slide 14 — Conclusion & Next Steps

![Slide 14 — Conclusion & Next Steps](screenshots/Slide%2014.webp)

Three numbered roadmap cards outline post-project execution phases: `01 Monitor` recurring KPIs using valid market filters and medians, `02 Extend` the archive with multi-year rolling sales to isolate secular price trends from seasonality, and `03 Enrich` the model with NYC PLUTO unit-area attributes and mortgage rate series.

### Slide 15 — Technical Appendix & Methodological Boundaries

![Slide 15 — Technical Appendix & Methodological Boundaries](screenshots/Slide%2015.webp)

Six reference tiles consolidate key technical definitions (`Valid Market Sales >= $10,000`, `Median $/Gross SqFt` excluding Co-ops), exact test statistics (`Kruskal-Wallis H = 13,184.67` and `11,176.09`, `Chi-Square = 1,190.13`, `Spearman rho = 0.5329`), and explicit methodological limits (12-month horizon, associative rather than causal scope, and incomplete Condo/Co-op floor area).

## Key Findings & Insights

Analysis of `83,772` deduplicated transactions reveals a deeply bifurcated New York City property market shaped by non-monetary transfer noise, extreme upper-tail capital concentration, and borough specialization.

- **Valid Market Filtering Eliminates Severe Bias:** Out of `83,772` clean records, only `58,332` (`69.63%`) represent valid arm's-length sales (`>= $10,000`), while `24,179` (`28.86%`) are non-monetary `$0`/`'-'` transfers and `1,261` (`1.51%`) are nominal transfers below `$10,000`.
- **Extreme Pareto Capital Concentration:** Transactions `>= $5M` make up only `4.06%` (`2,366` deals) of valid sales yet generate `46.82%` (`$41.73B`) of total market volume (`$89.14B`), and the top `1%` (`>= $14.07M`) account for `31.17%`.
- **Borough Asymmetry (Liquidity vs. Capital):** Queens leads transaction count (`18,045` valid sales, `30.93%`, median `$500K`), whereas Manhattan dominates dollar volume (`$48.08B`, `53.93%`, median `$1.175M`), with Brooklyn ranking second in both count (`15,249`) and value (`$20.05B`, median `$775K`).
- **Asset Class Divergence:** `1-3 Family & Small Res.` drives `44.58%` of unit sales (`26,007` deals, median `$580K`), whereas `Condo Apartments` (`$23.71B`, `26.60%`) and `Commercial & Institutional` (`$20.97B`, `23.52%` from just `3.49%` of deals) lead dollar volume.
- **Divergent Seasonal Peaks:** Residential unit activity peaks in June 2017 (`5,902` valid sales), whereas dollar volume spikes in December 2016 (`$10.52B`) and May 2017 (`$9.87B`, lifted by the `$2.21B` sale of 245 Park Avenue).

| Finding | Evidence / Metric | Interpretation |
|---|---|---|
| Citywide Market Baseline | `58,332` valid sales totaling `$89.14B`; Median `$640K` vs. Mean `$1.53M` (`2.39×`) | Mean is heavily pulled upward by mega-commercial assets; Median and IQR (`$389.3K–$1.10M`) must anchor retail pricing |
| Non-Monetary Rate by Borough | Manhattan `21.40%` non-valid vs. Brooklyn `36.04%` (`chi2 = 1,190.13`, `p < 1e-250`) | Reporting conventions and entity transfers vary sharply by borough, making uniform `>= $10K` filtering mandatory |
| Neighborhood Polarization | `Midtown CBD` (`$4.06B`, 150 sales) vs. `Flushing-North` (`2,159` sales, `$2.14B`) | Institutional capital clusters in Midtown/Financial Manhattan while retail liquidity concentrates in outer-borough hubs |
| Building Era U-Curve | `Pre-1920` median `$870K` & `2000-2017` `$865K` vs. `1950-1979` `$480K` | Pre-war stock in prime districts and new developments command higher valuations than post-war housing stock |
| Physical Area Association | Spearman `rho = 0.5329` (`gross_sqft` vs. price, `n = 28,335`) | Floor area shows the strongest rank association with sale price among available physical attributes |

## Reporting & Business Recommendations

Stakeholders should operationalize a dual-track market strategy backed by standardized non-parametric reporting rules to eliminate valuation distortion and align resources to NYC's structural divide.

1. **Mandate Median/IQR & Valid Market Filtering (High Priority):** Enforce the `sale_price >= $10,000` filter across all valuation dashboards and replace citywide arithmetic means with medians and interquartile ranges separated by `< $5M` retail and `>= $5M` institutional tiers.
2. **Split Brokerage & Portfolio Strategy into Two Tracks (High Priority):** Dedicate high-velocity residential teams to outer-borough liquidity corridors (`Flushing-North`, `Bedford Stuyvesant`, `Bayside`, `Forest Hills`) while assigning specialized institutional advisory teams to `Midtown CBD`, `Financial`, and `Upper East Side` (`>= $5M` deals).
3. **Align Operational Capacity to Seasonal Cadence (Medium Priority):** Scale residential marketing and closing support ahead of the May–June transaction surge while concentrating commercial deal-closing capacity during Q4 (December) and Q2 windows.
4. **Enrich Condo & Co-op Unit Area Data (Strategic Priority):** Integrate NYC PLUTO or offering-plan datasets to populate missing Condo unit square footage and separate individual Co-op unit sizes from building-level `gross_sqft` before computing unit `$/SqFt` benchmarks.

## Analysis Presentation

An executive 15-slide presentation deck (`NYC_Property_Sales_Market_Dynamics_Analysis.pptx`) was authored in Canva to communicate the end-to-end analytical workflow, data quality controls, KPI benchmarks, statistical findings, and prioritized action plan to non-technical decision-makers.

- **Deck Coverage:** Cover and Executive Summary (Slides 1–2), Business Problem & Objectives (Slides 3–4), Dataset & Preparation Pipeline (Slides 5–6), Star Schema & Overall KPIs (Slides 7–8), Key Findings across Boroughs, Property Groups, and Seasonality (Slides 9–11), and Strategic Insights, Action Plan, Roadmap, & Appendix (Slides 12–15).
- **PowerPoint Deliverable (`.pptx`):** [NYC_Property_Sales_Market_Dynamics_Analysis.pptx](presentation/NYC_Property_Sales_Market_Dynamics_Analysis.pptx)
- **PDF Deliverable (`.pdf`):** Not currently present in `presentation/` (`NYC_Property_Sales_Market_Dynamics_Analysis.pdf` is omitted from the local repository folder; only the `.pptx` export is tracked).

## Reproducibility & Execution

Both the Python analytical pipeline and the Power BI semantic model can be reproduced directly from the repository source files without modifying raw data.

1. **Clone the repository and navigate to the project directory:**
   ```bash
   git clone https://github.com/weztcy/NYC-Property-Sales-Market-Dynamics-Analysis.git
   cd "NYC Property Sales Market Dynamics Analysis"
   ```
2. **Create a Python virtual environment and install analytical dependencies:**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install pandas numpy scipy
   ```
3. **Run the profiling, cleaning/transformation, EDA/statistical testing, and DAX reconciliation scripts in sequence:**
   ```bash
   python scripts/01_profile_and_clean.py
   python scripts/02_clean_and_transform.py
   python scripts/03_eda_and_analysis.py
   python scripts/04_validate_model_reconciliation.py
   ```
4. **Open and refresh the Power BI Project:** Open [NYC_Property_Sales_Market_Dynamics_Analysis.pbip](dashboard/power_bi/NYC_Property_Sales_Market_Dynamics_Analysis.pbip) in Microsoft Power BI Desktop, verify the local file path parameter to `dataset/nyc-rolling-sales_transformed.csv` if prompted, and click **Refresh** to inspect the interactive `Market Dynamics Overview` dashboard.

## Contributing

Contributions that enhance data enrichment, multi-year longitudinal coverage, or model documentation are welcome through the standard GitHub workflow:

1. Fork the repository.
2. Create a feature branch (`git checkout -b feature/your-enhancement`).
3. Make your changes cleanly while preserving raw dataset integrity.
4. Validate Python outputs and DAX reconciliation via `python scripts/04_validate_model_reconciliation.py`.
5. Commit and push your branch to your fork.
6. Open a pull request with a clear explanation of the analytical or visual improvement.

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.

## Author & Contact

**Yohanes Dimas Pratama**

- GitHub: [github.com/weztcy](https://github.com/weztcy)
- Portfolio: [yohanesdimas.com](https://yohanesdimas.com)
- LinkedIn: [linkedin.com/in/yohanes-dimas](https://www.linkedin.com/in/yohanes-dimas)
