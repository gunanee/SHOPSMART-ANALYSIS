use shopsmart_db;
CREATE TABLE customers (
    customer_id INT PRIMARY KEY,
    customer_name VARCHAR(100),
    gender VARCHAR(20),
    age INT,
    city VARCHAR(50),
    state VARCHAR(50));
CREATE TABLE products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    unit_price DECIMAL(10,2),
    cost_price DECIMAL(10,2));
 CREATE TABLE orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    order_date DATE,
    customer_id INT,
    product_id INT,
    quantity INT,
    discount FLOAT,
    payment_mode VARCHAR(50),
    order_status VARCHAR(50),
    FOREIGN KEY (customer_id)
    REFERENCES customers(customer_id),
    FOREIGN KEY (product_id)
    REFERENCES products(product_id));
LOAD DATA INFILE
'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/customers.csv'
INTO TABLE customers
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(customer_id, customer_name, gender, age, city, state);
LOAD DATA INFILE
'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/products.csv'
INTO TABLE products
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(product_id, product_name, category, unit_price, cost_price);
LOAD DATA INFILE
'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/orders.csv'
INTO TABLE orders
FIELDS TERMINATED BY ','
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS
(order_id, order_date, customer_id, product_id,
 quantity, discount, payment_mode, order_status);
 # count
SELECT COUNT(*) FROM shopsmart_db.customers;
SELECT COUNT(*) FROM shopsmart_db.products;
SELECT COUNT(*) FROM shopsmart_db.orders;
# duplicates
USE shopsmart_db;
SELECT customer_id, COUNT(*) FROM customers GROUP BY customer_id HAVING COUNT(*) > 1;
SELECT product_id, COUNT(*) FROM products GROUP BY product_id HAVING COUNT(*) > 1;
SELECT order_id, COUNT(*) FROM orders GROUP BY order_id HAVING COUNT(*) > 1;
# missing values
SELECT * FROM customers WHERE customer_id IS NULL
   OR customer_name IS NULL
   OR gender IS NULL
   OR age IS NULL
   OR city IS NULL
   OR state IS NULL;
SELECT * FROM products WHERE product_id IS NULL
   OR product_name IS NULL
   OR category IS NULL
   OR unit_price IS NULL
   OR cost_price IS NULL;
SELECT * FROM orders WHERE order_id IS NULL
   OR order_date IS NULL
   OR customer_id IS NULL
   OR product_id IS NULL
   OR quantity IS NULL
   OR discount IS NULL
   OR payment_mode IS NULL
   OR order_status IS NULL;
   # relationship check
   SHOW CREATE TABLE customers;
   SHOW CREATE TABLE products;
   SHOW CREATE TABLE orders;

   
