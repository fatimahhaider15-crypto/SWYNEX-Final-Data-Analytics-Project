# SWYNEX-Final-Data-Analytics-Project

End-to-end retail e-commerce data analytics case study combining **problem framing, dataset profiling, Python & SQL cleaning pipelines, interactive KPI visualization, and actionable business insights**.

---

## 1. Problem Statement
Mid-market omnichannel retailer **NovaMart** experienced an **18.4% year-over-year revenue expansion** in FY 2025, yet net operating margin compressed unexpectedly during peak quarters. Leadership lacked visibility into whether margin erosion stemmed from excessive regional discounting, high-return payment channels, or rising fulfillment costs.

**Core Business Questions:**
1. Which regions and product categories drive profitable growth versus hidden margin leakage?
2. How severely do promotional discounts (15%–25%) erode net margin in underperforming regions?
3. What is the financial cost of product returns across payment methods (e.g., Cash on Delivery vs. Digital Payments)?

---

## 2. Dataset Information
- **Source File:** `raw_retail_orders.csv` (600 raw rows, 14 attributes)
- **Cleaned Output:** `cleaned_retail_orders.csv` (575 verified orders, 19 attributes)
- **Time Horizon:** January 2025 – December 2025 (FY 2025)
- **Granularity:** Order-line transaction level across 4 Regions (North, South, East, West), 4 Categories, and 3 Customer Segments.

---

## 3. Data Cleaning Process
| Step | Cleaning Transformation | Rows Before | Rows After | Records Affected |
| :--- | :--- | ---: | ---: | ---: |
| 1 | Remove Duplicate Order Records | 600 | 580 | 20 |
| 2 | Filter Negative Quantities & Price Outliers | 580 | 575 | 5 |
| 3 | Impute Missing Discounts, Segments & Shipping | 575 | 575 | 19 |
| 4 | Standardize Dates & Region Text Casing | 575 | 575 | 30 |
| 5 | Derive Revenue, COGS, Net Profit & Margin % | 575 | 575 | 575 |

---

## 4. Key Metrics & Dashboard Summary
- **Total Verified Orders:** 575
- **Total Net Revenue:** $213,495
- **Total Net Profit:** $43,269
- **Net Profit Margin:** 20.3%
- **Overall Return Rate:** 5.0%

---

## 5. Key Business Insights & Recommendations
1. **Curb Uncapped South Region Discounting:** South region orders carry excessive 15%–25% discounting, compressing margins well below the company benchmark. Capping non-seasonal promo tiers at 12% recovers significant net profit.
2. **COD Return Verification:** Cash on Delivery (COD) orders show markedly higher return rates than Card or Digital Wallet transactions, eroding contribution margin via two-way fulfillment fees. Adding SMS/OTP confirmation on COD orders > $150 cuts avoidable return loss.
3. **High-Margin Accessories Cross-Sell:** Accessories generate the highest gross margin (~50%), making bundled checkout offers alongside Electronics and Home & Office a zero-CAC lever to boost Average Order Value (AOV).

---

## 6. Repository Structure
```text
SWYNEX-Final-Data-Analytics-Project/
├── README.md
├── raw_retail_orders.csv
├── cleaned_retail_orders.csv
├── data_cleaning_and_analysis.py
└── sql_business_queries.sql
```

## 7. How to Run
```bash
pip install pandas numpy matplotlib
python data_cleaning_and_analysis.py
```
