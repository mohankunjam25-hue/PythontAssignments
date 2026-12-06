-- Report 1: Pune customers' orders (INNER JOIN)
SELECT customers.name, orders.item
FROM customers
INNER JOIN orders
ON customers.id = orders.customer_id
WHERE customers.city = 'Pune'
ORDER BY customers.name, orders.item;


-- Report 2: Customers who never ordered (LEFT JOIN)
SELECT customers.name, customers.city
FROM customers
LEFT JOIN orders
ON customers.id = orders.customer_id
WHERE orders.customer_id IS NULL
ORDER BY customers.name;


-- Report 3: Orders with no customer (RIGHT JOIN)
SELECT orders.id, orders.item, orders.amount
FROM customers
RIGHT JOIN orders
ON customers.id = orders.customer_id
WHERE customers.id IS NULL
ORDER BY orders.amount;


-- Report 4: Every customer with their orders (LEFT JOIN)
SELECT customers.name, orders.item, orders.amount
FROM customers
LEFT JOIN orders
ON customers.id = orders.customer_id
ORDER BY customers.name, orders.amount;
