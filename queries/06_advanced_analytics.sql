-- ADV-01: Customer revenue ranking (RANK, DENSE_RANK, ROW_NUMBER)
WITH customer_revenue AS (
    SELECT c.customer_id, CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
           SUM(oi.quantity * oi.unit_price) AS total_revenue
    FROM customers c JOIN orders o ON c.customer_id = o.customer_id
    JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY c.customer_id, c.first_name, c.last_name
)
SELECT customer_id, customer_name, total_revenue,
       RANK() OVER (ORDER BY total_revenue DESC) AS revenue_rank,
       DENSE_RANK() OVER (ORDER BY total_revenue DESC) AS dense_revenue_rank,
       ROW_NUMBER() OVER (ORDER BY total_revenue DESC) AS row_num
FROM customer_revenue ORDER BY total_revenue DESC;

-- ADV-02: Running cumulative monthly revenue
WITH monthly_sales AS (
    SELECT DATE_TRUNC('month', o.order_date)::DATE AS sales_month,
           SUM(oi.quantity * oi.unit_price) AS monthly_revenue
    FROM orders o JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY sales_month
)
SELECT sales_month, monthly_revenue,
       SUM(monthly_revenue) OVER (
           ORDER BY sales_month ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS cumulative_revenue
FROM monthly_sales ORDER BY sales_month;

-- ADV-03: Top 3 products by revenue within each category
WITH product_sales AS (
    SELECT p.product_id, p.product_name, p.category, SUM(oi.quantity) AS total_quantity_sold,
           SUM(oi.quantity * oi.unit_price) AS total_revenue
    FROM products p JOIN order_items oi ON p.product_id = oi.product_id
    GROUP BY p.product_id, p.product_name, p.category
),
ranked_products AS (
    SELECT *, DENSE_RANK() OVER (PARTITION BY category ORDER BY total_revenue DESC) AS category_rank
    FROM product_sales
)
SELECT * FROM ranked_products WHERE category_rank <= 3 ORDER BY category, category_rank;

-- ADV-04: Customers earning more than the average customer revenue
WITH customer_revenue AS (
    SELECT c.customer_id, CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
           SUM(oi.quantity * oi.unit_price) AS total_revenue
    FROM customers c JOIN orders o ON c.customer_id = o.customer_id
    JOIN order_items oi ON o.order_id = oi.order_id
    GROUP BY c.customer_id, c.first_name, c.last_name
)
SELECT * FROM customer_revenue
WHERE total_revenue > (SELECT AVG(total_revenue) FROM customer_revenue)
ORDER BY total_revenue DESC;
