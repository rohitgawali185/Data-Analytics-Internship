

-- ==========================================
-- DAY 21: RETAIL SALES BUSINESS ANALYSIS
-- Database: retail_sales.db
-- Table: retail_sales
-- ==========================================


-- 1. Total Revenue

SELECT
    ROUND(SUM(Sales), 2) AS Total_Revenue
FROM retail_sales;


-- 2. Total Orders

SELECT
    COUNT(DISTINCT "Order ID") AS Total_Orders
FROM retail_sales;


-- 3. Average Order Value

SELECT
    ROUND(
        SUM(Sales) / COUNT(DISTINCT "Order ID"),
        2
    ) AS Average_Order_Value
FROM retail_sales;


-- 4. Total Units Sold

SELECT
    SUM(Quantity) AS Total_Units_Sold
FROM retail_sales;


-- 5. Category-wise Revenue

SELECT
    Category,
    ROUND(SUM(Sales), 2) AS Total_Revenue
FROM retail_sales
GROUP BY Category
ORDER BY Total_Revenue DESC;


-- 6. Monthly Revenue

SELECT
    "Year-Month",
    ROUND(SUM(Sales), 2) AS Monthly_Revenue
FROM retail_sales
GROUP BY "Year-Month"
ORDER BY "Year-Month";


-- 7. Quarterly Revenue

SELECT
    "Year-Quarter",
    ROUND(SUM(Sales), 2) AS Quarterly_Revenue
FROM retail_sales
GROUP BY "Year-Quarter"
ORDER BY "Year-Quarter";


-- 8. Top 10 Products

SELECT
    "Product Name",
    ROUND(SUM(Sales), 2) AS Total_Revenue
FROM retail_sales
GROUP BY "Product Name"
ORDER BY Total_Revenue DESC
LIMIT 10;


-- 9. Region-wise Revenue

SELECT
    Region,
    ROUND(SUM(Sales), 2) AS Total_Revenue
FROM retail_sales
GROUP BY Region
ORDER BY Total_Revenue DESC;


-- 10. Segment-wise Revenue

SELECT
    Segment,
    ROUND(SUM(Sales), 2) AS Total_Revenue
FROM retail_sales
GROUP BY Segment
ORDER BY Total_Revenue DESC;

