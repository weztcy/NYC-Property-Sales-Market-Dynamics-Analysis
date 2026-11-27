# Portfolio Project Data — NYC Property Sales Market Dynamics Analysis

- **Category:** `data-analysis` (`Data Analytics`)
- **Accent Color:** `emerald`
- **Target Assets Folder:** `public/images/projects/nyc_property_sales_market/`
- **Required Local Images:** `banner.webp`, `slide01.webp` .. `slide15.webp`

## TypeScript Data (`ProjectCaseStudy`)

```typescript
{
  "id": "nyc-property-sales-market-dynamics-analysis",
  "code": "PRO-83 // DA-13",
  "title": "NYC Property Sales Market Dynamics Analysis",
  "category": "data-analysis",
  "categoryLabel": "Data Analytics",
  "year": "2026",
  "status": "Completed",
  "accentColor": "emerald",
  "repoUrl": "https://github.com/weztcy/NYC-Property-Sales-Market-Dynamics-Analysis",
  "license": "MIT License",
  "banner": "/images/projects/nyc_property_sales_market/banner.webp",
  "summary": "Hybrid Python and Power BI market study of 84,548 NYC property records isolating $89.14B in valid sales across boroughs, tiers, and seasonality.",
  "projectDescription": "Analyzes 84,548 NYC Department of Finance rolling property sales across five boroughs using Python statistical testing and a Power BI Star Schema dashboard. Separates $89.14B in arm's-length sales from non-monetary transfers to benchmark liquidity, Pareto concentration, and valuation.",
  "architectureSummary": "Raw CSV -> Python Profiling, Cleaning & Star Schema Prep -> Power BI DAX Semantic Model & 16:9 Executive Dashboard -> Canva 15-Slide Deck",
  "techStack": [
    "Python",
    "Pandas",
    "NumPy",
    "SciPy",
    "Power BI",
    "Power Query",
    "DAX",
    "Canva"
  ],
  "telemetryMatrix": {
    "projectType": "Hybrid Python & Power BI Analytics",
    "targetPlatform": "Power BI Desktop & Python CLI",
    "primaryDomain": "NYC Real Estate Market Intelligence",
    "architecturePipeline": "CSV ETL -> Star Schema -> DAX -> Dashboard",
    "testingAndAudit": "Verified",
    "projectStatus": "Completed",
    "projectYear": "2026"
  },
  "dataAnalyticsProjectInfo": {
    "projectType": "Star Schema BI Dashboard & Statistical Market Study",
    "developmentStatus": "Completed",
    "analysisYear": "2026",
    "dataDomain": "Urban Real Estate & Property Valuation",
    "projectCategory": "Data Analytics"
  },
  "dataAnalyticsBusinessContext": "Raw NYC rolling sales filings mix genuine market transactions with nearly 29% non-monetary deed transfers and multi-billion-dollar commercial closings. Without strict segmentation and non-parametric benchmarks, stakeholders risk distorted valuations and misallocated capital across boroughs.",
  "dataAnalyticsAnalyticalObjectives": [
    {
      "title": "Market Signal Isolation",
      "description": "Separate valid arm's-length transactions (>= $10,000) from non-monetary ($0 / '-') and nominal (< $10,000) transfers.",
      "targetMetric": "Valid Market Sales Ratio (%)"
    },
    {
      "title": "Borough Liquidity vs. Capital Profiling",
      "description": "Compare transaction counts, total dollar volume, median price, and price per gross square foot across all five NYC boroughs.",
      "targetMetric": "Total Volume ($) & Median Price ($)"
    },
    {
      "title": "Asset Class & Pareto Concentration",
      "description": "Measure dollar share by property group and quantify upper-tail capital concentration across five price tiers.",
      "targetMetric": "Volume Share (%) by Price Tier"
    },
    {
      "title": "Seasonality & Physical Price Drivers",
      "description": "Evaluate monthly transaction and value cadence alongside neighborhood rankings and Spearman correlations with physical size.",
      "targetMetric": "Monthly Cadence & Spearman Rho"
    }
  ],
  "dataAnalyticsDatasetOverview": {
    "dataSource": "NYC Department of Finance Rolling Sales Archive (nyc-rolling-sales.csv)",
    "dataPeriod": "2016-09-01 to 2017-08-31",
    "recordsCount": "83,772 Clean Records (from 84,548 Raw)",
    "variablesCount": "40 Transformed Columns (from 22 Raw)",
    "description": "Covers 12 months of property transfers across 5 NYC boroughs, 254 neighborhoods, and 47 building class categories, refined into a deduplicated 40-column analytical dataset and Power BI Star Schema."
  },
  "dataAnalyticsDataPreparation": [
    {
      "step": "01",
      "title": "Schema Pruning & Whitespace Normalization",
      "description": "Removed the 100% empty EASE-MENT column, preserved Unnamed: 0 as source row index, and trimmed internal multi-spaces across all text columns.",
      "badge": "Schema Hygiene"
    },
    {
      "step": "02",
      "title": "Exact Transaction Deduplication",
      "description": "Eliminated 776 identical duplicate rows across 21 business columns after whitespace normalization, reducing 84,548 raw rows to 83,772 unique records.",
      "badge": "Deduplication"
    },
    {
      "step": "03",
      "title": "Cross-Borough Placeholder Standardization",
      "description": "Unified '-' (Manhattan, Queens, Staten Island) and '0' (Bronx, Brooklyn) unpriced conventions to NULL and replaced invalid Year Built 1111/0 placeholders.",
      "badge": "Standardization"
    },
    {
      "step": "04",
      "title": "Market Filtering & Co-op SqFt Safeguard",
      "description": "Engineered price_status, is_valid_market_sale (>= $10K), property_group, price_tier, BBL keys, and price_per_gross_sqft excluding building-level Co-op areas.",
      "badge": "Feature Engineering"
    }
  ],
  "analyticalMethodology": {
    "summary": "Combines a normalized Power BI Star Schema and DAX semantic layer with non-parametric statistical testing in Python. Because valid market prices exhibit extreme right-skewness (113.82), Median, IQR, Kruskal-Wallis H, Chi-Square, and Spearman rho replace parametric assumptions.",
    "methods": [
      {
        "name": "Star Schema & DAX Semantic Modeling",
        "description": "Normalized Fact_Property_Sales against Dim_Borough, Dim_Date, and Dim_Property_Group with centralized market-filtered measures.",
        "badge": "Data Modeling"
      },
      {
        "name": "Kruskal-Wallis H-Test",
        "description": "Evaluated non-parametric price distribution differences across five boroughs (H = 13,184.67) and seven property groups (H = 11,176.09).",
        "badge": "Hypothesis Testing"
      },
      {
        "name": "Chi-Square Independence Test",
        "description": "Tested whether valid market sale vs. non-monetary transfer proportions vary significantly across NYC boroughs (chi2 = 1,190.13).",
        "badge": "Categorical Audit"
      },
      {
        "name": "Spearman Rank Correlation & Pareto Profiling",
        "description": "Measured monotonic associations between market price and physical attributes alongside top-tier dollar concentration.",
        "badge": "Correlation & Pareto"
      }
    ]
  },
  "analysisWorkflow": {
    "summary": "End-to-end 10-stage analytical pipeline spanning business framing, Python profiling, cleaning, Star Schema modeling, statistical testing, Power BI dashboarding, and executive presentation.",
    "steps": [
      {
        "stepNumber": "01",
        "phase": "Framing",
        "title": "Business Understanding",
        "description": "Defined the core valuation distortion problem, five analytical questions, and seven standardized market KPIs."
      },
      {
        "stepNumber": "02",
        "phase": "Discovery",
        "title": "Data Understanding & Profiling",
        "description": "Audited 84,548 raw records, identifying 776 duplicates, '-' vs. '0' borough discrepancies, and 113.82 price skewness."
      },
      {
        "stepNumber": "03",
        "phase": "Preparation",
        "title": "Data Cleaning & Feature Engineering",
        "description": "Produced 83,772 clean records with 40 engineered attributes including BBL keys, market flags, price tiers, and building eras."
      },
      {
        "stepNumber": "04",
        "phase": "Modeling",
        "title": "Power BI Star Schema & Reconciliation",
        "description": "Built TMDL tables and DAX measures reconciled 100% against Python verification scripts."
      },
      {
        "stepNumber": "05",
        "phase": "Analysis",
        "title": "EDA & Non-Parametric Testing",
        "description": "Quantified borough asymmetry, Pareto concentration, monthly cadence, and Kruskal-Wallis/Chi-Square/Spearman metrics."
      },
      {
        "stepNumber": "06",
        "phase": "Delivery",
        "title": "Executive Dashboard & Presentation",
        "description": "Exported the 16:9 dark-mode Power BI dashboard and delivered a 15-slide Canva presentation with prioritized recommendations."
      }
    ]
  },
  "dataAnalyticsPresentationSlides": [
    {
      "slideNumber": 1,
      "title": "Title & Project Framing",
      "imageUrl": "/images/projects/nyc_property_sales_market/slide01.webp"
    },
    {
      "slideNumber": 2,
      "title": "Executive Summary & Pareto Capital Split",
      "imageUrl": "/images/projects/nyc_property_sales_market/slide02.webp"
    },
    {
      "slideNumber": 3,
      "title": "Business Problem: Mixed Signals in Raw Rolling Sales",
      "imageUrl": "/images/projects/nyc_property_sales_market/slide03.webp"
    },
    {
      "slideNumber": 4,
      "title": "Business Objectives & Five Analytical Questions",
      "imageUrl": "/images/projects/nyc_property_sales_market/slide04.webp"
    },
    {
      "slideNumber": 5,
      "title": "Dataset Overview & Scope",
      "imageUrl": "/images/projects/nyc_property_sales_market/slide05.webp"
    },
    {
      "slideNumber": 6,
      "title": "Data Quality & Preparation Pipeline",
      "imageUrl": "/images/projects/nyc_property_sales_market/slide06.webp"
    },
    {
      "slideNumber": 7,
      "title": "Analytical Methodology & Star Schema Architecture",
      "imageUrl": "/images/projects/nyc_property_sales_market/slide07.webp"
    },
    {
      "slideNumber": 8,
      "title": "Overall Performance Overview",
      "imageUrl": "/images/projects/nyc_property_sales_market/slide08.webp"
    },
    {
      "slideNumber": 9,
      "title": "Key Findings I: Borough Asymmetry (Liquidity vs. Capital)",
      "imageUrl": "/images/projects/nyc_property_sales_market/slide09.webp"
    },
    {
      "slideNumber": 10,
      "title": "Key Findings II: Property Groups & Pareto Concentration",
      "imageUrl": "/images/projects/nyc_property_sales_market/slide10.webp"
    },
    {
      "slideNumber": 11,
      "title": "Key Findings III: Monthly Seasonality, Neighborhoods & Physical Drivers",
      "imageUrl": "/images/projects/nyc_property_sales_market/slide11.webp"
    },
    {
      "slideNumber": 12,
      "title": "Business Insights & Strategic Implications",
      "imageUrl": "/images/projects/nyc_property_sales_market/slide12.webp"
    },
    {
      "slideNumber": 13,
      "title": "Business Recommendations & Action Plan",
      "imageUrl": "/images/projects/nyc_property_sales_market/slide13.webp"
    },
    {
      "slideNumber": 14,
      "title": "Conclusion & Next Steps",
      "imageUrl": "/images/projects/nyc_property_sales_market/slide14.webp"
    },
    {
      "slideNumber": 15,
      "title": "Technical Appendix & Methodological Boundaries",
      "imageUrl": "/images/projects/nyc_property_sales_market/slide15.webp"
    }
  ],
  "dataAnalyticsKeyFindings": [
    {
      "metricValue": "$89.14B",
      "metricLabel": "Valid Market Volume",
      "title": "Valid Sales Account for 69.63% of Clean Filings",
      "description": "Out of 83,772 clean records, 58,332 arm's-length sales (>= $10K) generated $89.14B, while 28.86% were non-monetary and 1.51% were nominal transfers.",
      "impactTag": "Data Integrity"
    },
    {
      "metricValue": "46.82%",
      "metricLabel": "Value Share (>= $5M)",
      "title": "Extreme Pareto Capital Concentration",
      "description": "Just 2,366 transactions at or above $5M (4.06% of valid deals) captured 46.82% ($41.73B) of total market value, pushing mean price 2.39x above the $640K median.",
      "impactTag": "Pareto Risk"
    },
    {
      "metricValue": "53.93%",
      "metricLabel": "Manhattan Value Share",
      "title": "Borough Asymmetry: Queens Liquidity vs. Manhattan Capital",
      "description": "Queens led transaction count with 18,045 valid sales (30.93%, median $500K), while Manhattan captured $48.08B (53.93% of dollars, median $1.18M).",
      "impactTag": "Geographic Split"
    },
    {
      "metricValue": "26.60%",
      "metricLabel": "Condo Volume Share",
      "title": "Condos & Commercial Lead Value; 1-3 Family Leads Count",
      "description": "1-3 Family homes drove 44.58% of unit volume, whereas Condo Apartments ($23.71B) and Commercial assets ($20.97B from 3.49% of deals) led dollar value.",
      "impactTag": "Asset Mix"
    },
    {
      "metricValue": "0.5329",
      "metricLabel": "Spearman Rho (SqFt)",
      "title": "Divergent Seasonal Peaks & Area Association",
      "description": "Unit sales peaked in June 2017 (5,902) while dollar volume spiked in December 2016 ($10.52B) and May 2017 ($9.87B); gross_sqft correlated moderately with price.",
      "impactTag": "Market Drivers"
    }
  ],
  "recommendationsAndConclusion": {
    "recommendations": [
      {
        "title": "Mandate Valid-Sale Filtering & Median/IQR Reporting",
        "action": "Enforce sale_price >= $10,000 across all valuation models and report medians with interquartile ranges segmented by < $5M retail vs. >= $5M institutional tiers.",
        "priority": "HIGH"
      },
      {
        "title": "Operationalize Dual-Track Borough Strategy",
        "action": "Deploy high-velocity residential brokerage teams to Queens and Brooklyn liquidity hubs (Flushing-North, Bedford Stuyvesant) and institutional teams to Midtown CBD and Financial.",
        "priority": "HIGH"
      },
      {
        "title": "Align Staffing & Marketing to Seasonal Peaks",
        "action": "Scale residential transaction capacity ahead of the May-June unit peak while concentrating commercial closing resources in Q4 (December) and Q2.",
        "priority": "MEDIUM"
      },
      {
        "title": "Enrich Condo & Co-op Unit Area Metadata",
        "action": "Integrate NYC PLUTO or offering-plan square footage before calculating unit-level $/SqFt valuations across Condo and Co-op portfolios.",
        "priority": "STRATEGIC"
      }
    ],
    "conclusion": "New York City's property market operates across two distinct tracks: high-volume residential liquidity in Queens and Brooklyn versus concentrated institutional capital in Manhattan. Standardizing Median/IQR metrics and valid-sale filtering ensures accurate valuation and sharper portfolio allocation."
  },
  "dataAnalyticsSupportingFiles": [
    {
      "name": "nyc-rolling-sales.csv",
      "format": "CSV"
    },
    {
      "name": "nyc-rolling-sales_cleaned.csv",
      "format": "CSV"
    },
    {
      "name": "nyc-rolling-sales_transformed.csv",
      "format": "CSV"
    },
    {
      "name": "01_profile_and_clean.py",
      "format": "PY"
    },
    {
      "name": "02_clean_and_transform.py",
      "format": "PY"
    },
    {
      "name": "03_eda_and_analysis.py",
      "format": "PY"
    },
    {
      "name": "04_validate_model_reconciliation.py",
      "format": "PY"
    },
    {
      "name": "NYC_Property_Sales_Market_Dynamics_Analysis.pbip",
      "format": "PBIP"
    },
    {
      "name": "dashboard_power_bi_16x9.png",
      "format": "PNG"
    },
    {
      "name": "NYC_Property_Sales_Market_Dynamics_Analysis.pptx",
      "format": "PPTX"
    }
  ]
}
```
