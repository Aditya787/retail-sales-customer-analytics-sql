-- SA-01: Total revenue, order count, and average order value (gross item sales)
SELECT COUNT(DISTINCT o.order_id) AS total_orders,
       SUM(oi.quantity * oi.unit_price) AS total_revenue,
       SUM(oi.quantity * oi.unit_price) / NULLIF(COUNT(DISTINCT o.order_id), 0) AS average_order_value
FROM orders o JOIN order_items oi ON o.order_id = oi.order_id;

-- SA-02: Monthly sales trend
SELECT DATE_TRUNC('month', o.order_date)::DATE AS sales_month,
       COUNT(DISTINCT o.order_id) AS total_orders, SUM(oi.quantity) AS total_units_sold,
       SUM(oi.quantity * oi.unit_price) AS monthly_revenue
FROM orders o JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY sales_month ORDER BY sales_month;

-- SA-03: Revenue by order status
SELECT o.order_status, COUNT(DISTINCT o.order_id) AS total_orders,
       SUM(oi.quantity * oi.unit_price) AS total_revenue
FROM orders o JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY o.order_status ORDER BY total_revenue DESC;

-- SA-04: Sales by shipping city
SELECT o.shipping_city, COUNT(DISTINCT o.order_id) AS total_orders,
       SUM(oi.quantity) AS total_units, SUM(oi.quantity * oi.unit_price) AS total_revenue
FROM orders o JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY o.shipping_city ORDER BY total_revenue DESC;

-- SA-05: Month-over-month revenue growth
WITH monthly_sales AS (
    SELECT DATE_TRUNC('month', o.order_date)::DATE AS sales_month,
           SUM(oi.quantity * oi.unit_price) AS revenue
    FROM orders o JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY sales_month
),
sales_with_previous_month AS (
    SELECT sales_month, revenue,
           LAG(revenue) OVER (ORDER BY sales_month) AS previous_month_revenue
    FROM monthly_sales
)
SELECT sales_month, revenue, previous_month_revenue,
       ROUND(((revenue - previous_month_revenue) / NULLIF(previous_month_revenue, 0)) * 100, 2) AS growth_percentage
FROM sales_with_previous_month ORDER BY sales_month;
