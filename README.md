# Fix the N+1 problem

## Problem

An endpoint returns 50 orders with customer names. The initial query fetches 50 orders, followed by one additional query per order to retrieve its customer. This is the N+1 problem: 1 + 50 = 51 queries. These extra database round trips increase overhead and response latency.

## Before optimization

```python
orders = Order.objects.order_by("id")[:50]
for order in orders:
    print(order.id, order.customer.name)
```

Expected queries: 51 (one for the orders and 50 for customers).

## After optimization (Django ORM)

```python
orders = Order.objects.select_related("customer").order_by("id")[:50]
for order in orders:
    print(order.id, order.customer.name)
```

Assuming customer is a non-null ForeignKey, select_related() retrieves orders and related customers using a SQL JOIN in a single query. Accessing customer names then requires no additional query.

## Equivalent SQL (MySQL / PostgreSQL)

```sql
-- Optimized SQL (MySQL/PostgreSQL).
-- Assumes orders.customer_id references customers.id and is non-null.
SELECT o.id, c.name AS customer_name
FROM orders AS o
JOIN customers AS c ON c.id = o.customer_id
ORDER BY o.id
LIMIT 50;
```

| Approach | Expected queries for 50 orders |
| --- | ---: |
| Before | 51 |
| After | 1 |

The optimized implementation satisfies the requirement of at most two queries.

## Files and usage

- `solution.py`: Before-and-after Django ORM functions accepting the application's Order model.
- `solution.sql`: Equivalent SQL JOIN query.

The models and table names are illustrative, and the query counts are expected for this example rather than measured against a live application.
