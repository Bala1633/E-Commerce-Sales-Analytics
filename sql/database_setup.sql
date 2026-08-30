CREATE DATABASE ecommerce_analytics;

USE ecommerce_analytics;

CREATE TABLE ecommerce_sales (
    order_id INT PRIMARY KEY,
    customer_id INT,
    customer_name VARCHAR(100),
    city VARCHAR(100),
    category VARCHAR(100),
    product VARCHAR(100),
    quantity INT,
    unit_price DECIMAL(12,2),
    discount_percent DECIMAL(5,2),
    discount_amount DECIMAL(12,2),
    total_amount DECIMAL(12,2),
    payment_method VARCHAR(50),
    order_date DATE,
    year INT,
    month INT,
    month_name VARCHAR(20),
    quarter VARCHAR(5),
    gross_sales DECIMAL(12,2)
);