-- PA-01: Top 10 products by quantity sold
SELECT p.product_id, p.product_name, p.category, SUM(oi.quantity) AS total_quantity_sold,
       SUM(oi.quantity * oi.unit_price) AS total_revenue
FROM products p JOIN order_items oi ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_name, p.category
ORDER BY total_quantity_sold DESC LIMIT 10;

-- PA-02: Revenue by category
SELECT p.category, COUNT(DISTINCT o.order_id) AS total_orders, SUM(oi.quantity) AS total_units_sold,
       SUM(oi.quantity * oi.unit_price) AS total_revenue
FROM products p JOIN order_items oi ON p.product_id = oi.product_id
JOIN orders o ON oi.order_id = o.order_id
GROUP BY p.category ORDER BY total_revenue DESC;

-- PA-03: Products never sold
SELECT p.product_id, p.product_name, p.category, p.price, p.stock_quantity
FROM products p LEFT JOIN order_items oi ON p.product_id = oi.product_id
WHERE oi.product_id IS NULL ORDER BY p.category, p.product_name;

-- PA-04: Revenue and quantity by product
SELECT p.product_id, p.product_name, p.category, p.price AS current_price,
       SUM(oi.quantity) AS total_units_sold, SUM(oi.quantity * oi.unit_price) AS total_revenue
FROM products p JOIN order_items oi ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_name, p.category, p.price
ORDER BY total_revenue DESC;
