-- SWYNEX Final Data Analytics Project
-- SQL Data Cleaning & Business Intelligence Queries

-- 1. Check duplicate order IDs
SELECT order_id, COUNT(*) AS occurrences
FROM raw_retail_orders
GROUP BY order_id
HAVING COUNT(*) > 1;

-- 2. Regional Revenue, Margin & Discount Leakage Analysis
SELECT
  TRIM(INITCAP(region)) AS region_clean,
  COUNT(*) AS total_orders,
  ROUND(SUM(net_revenue), 2) AS total_net_revenue,
  ROUND(SUM(profit), 2) AS total_profit,
  ROUND((SUM(profit) / NULLIF(SUM(net_revenue), 0)) * 100, 2) AS net_margin_pct,
  ROUND(AVG(discount_pct), 2) AS avg_discount_pct,
  ROUND(AVG(CASE WHEN returned THEN 1.0 ELSE 0.0 END) * 100, 2) AS return_rate_pct
FROM cleaned_retail_orders
GROUP BY 1
ORDER BY total_net_revenue DESC;

-- 3. Monthly Revenue Trend & Return Impact
SELECT
  DATE_TRUNC('month', order_date) AS order_month,
  COUNT(*) AS orders,
  ROUND(SUM(gross_sales), 2) AS gross_sales,
  ROUND(SUM(net_revenue), 2) AS net_revenue,
  ROUND(SUM(profit), 2) AS net_profit
FROM cleaned_retail_orders
GROUP BY 1
ORDER BY 1;

-- 4. Payment Method Return Risk Audit
SELECT
  payment_method,
  COUNT(*) AS order_count,
  ROUND(AVG(CASE WHEN returned THEN 1.0 ELSE 0.0 END) * 100, 2) AS return_rate_pct,
  ROUND(SUM(profit), 2) AS total_profit
FROM cleaned_retail_orders
GROUP BY 1
ORDER BY return_rate_pct DESC;
