-- Task 3: SQL for Data Analysis
-- E-commerce Sales Analysis | SQLite
-- Run this script on a fresh SQLite database.

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    city TEXT
);
CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT,
    price REAL
);
CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date TEXT
);
CREATE TABLE order_items (
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER
);

INSERT INTO customers VALUES
(1, 'Rahul', 'Bangalore'), (2, 'Priya', 'Chennai'),
(3, 'Amit', 'Mumbai'), (4, 'Sneha', 'Hyderabad'), (5, 'Kiran', 'Delhi');
INSERT INTO products VALUES
(101, 'Laptop', 55000), (102, 'Mobile', 20000),
(103, 'Headphones', 1500), (104, 'Keyboard', 800), (105, 'Mouse', 500);
INSERT INTO orders VALUES
(1001, 1, '2025-01-10'), (1002, 2, '2025-01-12'),
(1003, 3, '2025-01-15'), (1004, 1, '2025-02-01'),
(1005, 4, '2025-02-05'), (1006, 5, '2025-02-10');
INSERT INTO order_items VALUES
(1001, 101, 1), (1002, 102, 2), (1003, 103, 3),
(1004, 104, 2), (1005, 105, 4), (1006, 102, 1);

-- Basic queries
SELECT * FROM customers;
SELECT * FROM products;
SELECT * FROM orders;
SELECT * FROM order_items;
SELECT product_name, price FROM products
WHERE price > 1000 ORDER BY price DESC;

-- Aggregation and grouping
SELECT p.product_name, SUM(oi.quantity) AS total_quantity_sold
FROM products p INNER JOIN order_items oi ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_name
ORDER BY total_quantity_sold DESC, p.product_name;
SELECT ROUND(AVG(price), 2) AS average_product_price FROM products;

-- INNER JOIN
SELECT c.customer_name, o.order_id, o.order_date
FROM customers c INNER JOIN orders o ON c.customer_id = o.customer_id
ORDER BY o.order_id;

-- LEFT JOIN
SELECT c.customer_name, o.order_id
FROM customers c LEFT JOIN orders o ON c.customer_id = o.customer_id
ORDER BY c.customer_id, o.order_id;

-- RIGHT JOIN (SQLite 3.39+)
SELECT c.customer_name, o.order_id, o.order_date
FROM customers c RIGHT JOIN orders o ON c.customer_id = o.customer_id
ORDER BY o.order_id;

-- Subquery
SELECT product_name, price FROM products
WHERE price > (SELECT AVG(price) FROM products);

-- Reusable analysis view
CREATE VIEW sales_summary AS
SELECT p.product_name, SUM(oi.quantity * p.price) AS total_sales
FROM products p INNER JOIN order_items oi ON p.product_id = oi.product_id
GROUP BY p.product_id, p.product_name;
SELECT * FROM sales_summary ORDER BY total_sales DESC;

-- Index and query plan
CREATE INDEX idx_orders_customer ON orders(customer_id);
EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 1;
