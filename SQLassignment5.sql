-- Query 1: Each city with its total amount, biggest first (INNER JOIN)
SELECT customers.city, SUM(orders.amount) AS total
FROM customers
INNER JOIN orders
ON customers.id = orders.customer_id
GROUP BY customers.city
ORDER BY total DESC;


-- Query 2: Each item with its number of orders and total
SELECT
    orders.item,
    COUNT(orders.id) AS num_orders,
    SUM(orders.amount) AS total
FROM orders
GROUP BY orders.item
ORDER BY num_orders DESC, orders.item ASC;
