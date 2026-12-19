-- Optimized SQL (MySQL/PostgreSQL).
-- Assumes orders.customer_id references customers.id and is non-null.
SELECT o.id, c.name AS customer_name
FROM orders AS o
JOIN customers AS c ON c.id = o.customer_id
ORDER BY o.id
LIMIT 50;
