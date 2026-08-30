-- =====================================================
-- E-COMMERCE SALES & CUSTOMER ANALYTICS
-- SQL Analysis
-- =====================================================

USE ecommerce_analytics;

-- 1. OVERALL BUSINESS KPIs

SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS total_customers,
    SUM(quantity) AS total_units_sold,
    ROUND(SUM(gross_sales), 2) AS gross_sales,
    ROUND(SUM(discount_amount), 2) AS total_discount,
    ROUND(SUM(total_amount), 2) AS total_revenue,
    ROUND(AVG(total_amount), 2) AS average_order_value
FROM ecommerce_sales;


-- 2. MONTHLY REVENUE ANALYSIS

SELECT
    month,
    month_name,
    ROUND(SUM(total_amount), 2) AS monthly_revenue
FROM ecommerce_sales
GROUP BY month, month_name
ORDER BY month;


-- 3. REVENUE BY CATEGORY

SELECT
    category,
    ROUND(SUM(total_amount), 2) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders
FROM ecommerce_sales
GROUP BY category
ORDER BY total_revenue DESC;


-- 4. REVENUE BY CITY

SELECT
    city,
    ROUND(SUM(total_amount), 2) AS total_revenue,
    COUNT(DISTINCT order_id) AS total_orders
FROM ecommerce_sales
GROUP BY city
ORDER BY total_revenue DESC;


-- 5. PRODUCT PERFORMANCE

SELECT
    product,
    category,
    SUM(quantity) AS units_sold,
    ROUND(SUM(total_amount), 2) AS total_revenue
FROM ecommerce_sales
GROUP BY product, category
ORDER BY total_revenue DESC;


-- 6. PAYMENT METHOD ANALYSIS

SELECT
    payment_method,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(total_amount), 2) AS total_revenue
FROM ecommerce_sales
GROUP BY payment_method
ORDER BY total_orders DESC;


-- 7. TOP 10 CUSTOMERS BY REVENUE

SELECT
    customer_id,
    ROUND(SUM(total_amount), 2) AS total_spent,
    COUNT(DISTINCT order_id) AS total_orders
FROM ecommerce_sales
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 10;