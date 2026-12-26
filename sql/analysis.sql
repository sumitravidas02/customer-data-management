-- 1. View customer data
SELECT * FROM customer_orders;

-- 2. Total customers
SELECT COUNT(DISTINCT customer_id)
FROM customer_orders;

-- 3. Total revenue
SELECT SUM(amount) AS total_revenue
FROM customer_orders;

-- 4. Customer purchasing behavior
SELECT
    customer_id,
    customer_name,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(amount) AS total_spending
FROM customer_orders
GROUP BY customer_id, customer_name
ORDER BY total_spending DESC;

-- 5. City-wise customer analysis
SELECT
    city,
    COUNT(DISTINCT customer_id) AS customers,
    SUM(amount) AS revenue
FROM customer_orders
GROUP BY city
ORDER BY revenue DESC;

-- 6. Repeat customers
SELECT
    customer_id,
    COUNT(DISTINCT order_id) AS total_orders
FROM customer_orders
GROUP BY customer_id
HAVING COUNT(DISTINCT order_id) > 1;

-- 7. Monthly revenue
SELECT
    strftime('%Y-%m', order_date) AS month,
    SUM(amount) AS revenue
FROM customer_orders
GROUP BY month
ORDER BY month;

-- 8. Average customer spending
SELECT
    AVG(customer_spending) AS average_spending
FROM (
    SELECT customer_id, SUM(amount) AS customer_spending
    FROM customer_orders
    GROUP BY customer_id
);