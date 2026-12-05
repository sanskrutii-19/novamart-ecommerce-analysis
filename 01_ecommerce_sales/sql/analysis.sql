-- Load ecommerce_orders.csv into a table named ecommerce_orders.
-- 1. Overall delivered-order KPIs
SELECT
  COUNT(DISTINCT order_id) AS delivered_orders,
  ROUND(SUM(sales), 2) AS revenue,
  ROUND(SUM(profit), 2) AS profit,
  ROUND(100.0 * SUM(profit) / NULLIF(SUM(sales), 0), 2) AS profit_margin_pct
FROM ecommerce_orders
WHERE order_status = 'Delivered';

-- 2. Monthly trend
SELECT strftime('%Y-%m', order_date) AS month,
       ROUND(SUM(sales), 2) AS revenue,
       ROUND(SUM(profit), 2) AS profit
FROM ecommerce_orders
WHERE order_status = 'Delivered'
GROUP BY strftime('%Y-%m', order_date)
ORDER BY month;

-- 3. Category performance
SELECT category, ROUND(SUM(sales),2) AS revenue,
       ROUND(SUM(profit),2) AS profit,
       SUM(quantity) AS units
FROM ecommerce_orders
WHERE order_status = 'Delivered'
GROUP BY category
ORDER BY revenue DESC;

-- 4. Region ranking
SELECT region, ROUND(SUM(sales),2) AS revenue,
       ROUND(100.0*SUM(profit)/NULLIF(SUM(sales),0),2) AS margin_pct
FROM ecommerce_orders
WHERE order_status = 'Delivered'
GROUP BY region
ORDER BY revenue DESC;

-- 5. High-discount orders with weak/negative profit
SELECT order_id, category, discount_pct, sales, profit
FROM ecommerce_orders
WHERE order_status = 'Delivered'
  AND discount_pct >= 0.15
  AND profit <= 0
ORDER BY profit;
