-- CA-01: Top 10 customers by revenue
SELECT c.customer_id, CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
       COUNT(DISTINCT o.order_id) AS total_orders, SUM(oi.quantity) AS total_quantity_purchased,
       SUM(oi.quantity * oi.unit_price) AS total_revenue
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY c.customer_id, c.first_name, c.last_name
ORDER BY total_revenue DESC LIMIT 10;

-- CA-02: Customers with most orders
SELECT c.customer_id, CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
       COUNT(o.order_id) AS total_orders
FROM customers c JOIN orders o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.first_name, c.last_name
ORDER BY total_orders DESC LIMIT 10;

-- CA-03: One-time vs repeat customers
WITH customer_orders AS (
    SELECT customer_id, COUNT(order_id) AS total_orders
    FROM orders GROUP BY customer_id
)
SELECT CASE WHEN total_orders = 1 THEN 'One-time customer' ELSE 'Repeat customer' END AS customer_type,
       COUNT(*) AS customer_count
FROM customer_orders
GROUP BY customer_type ORDER BY customer_count DESC;

-- CA-04: Customers who have never placed an order
SELECT c.customer_id, c.first_name, c.last_name, c.email, c.signup_date
FROM customers c LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL ORDER BY c.signup_date;

-- CA-05: Inactive customers with purchase history
SELECT c.customer_id, CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
       COUNT(DISTINCT o.order_id) AS total_orders,
       SUM(oi.quantity * oi.unit_price) AS lifetime_revenue
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE c.is_active = FALSE
GROUP BY c.customer_id, c.first_name, c.last_name
ORDER BY lifetime_revenue DESC;
