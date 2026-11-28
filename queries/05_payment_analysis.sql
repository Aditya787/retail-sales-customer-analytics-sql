-- PAY-01: Payment status distribution
SELECT payment_status, COUNT(*) AS payment_count, SUM(amount) AS total_payment_amount
FROM payments GROUP BY payment_status ORDER BY payment_count DESC;

-- PAY-02: Payment method analysis
SELECT payment_method, COUNT(*) AS total_transactions, SUM(amount) AS total_amount
FROM payments GROUP BY payment_method ORDER BY total_transactions DESC;

-- PAY-03: Failed payment details
SELECT payment_id, order_id, payment_method, amount, payment_date, transaction_reference
FROM payments WHERE payment_status = 'Failed' ORDER BY payment_date DESC;

-- PAY-04: Orders with multiple payment attempts
SELECT order_id, COUNT(*) AS payment_attempts,
       SUM(CASE WHEN payment_status = 'Success' THEN 1 ELSE 0 END) AS successful_attempts,
       SUM(CASE WHEN payment_status = 'Failed' THEN 1 ELSE 0 END) AS failed_attempts,
       SUM(CASE WHEN payment_status = 'Pending' THEN 1 ELSE 0 END) AS pending_attempts
FROM payments GROUP BY order_id HAVING COUNT(*) > 1
ORDER BY payment_attempts DESC;
