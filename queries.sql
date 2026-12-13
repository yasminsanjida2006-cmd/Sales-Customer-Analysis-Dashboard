-- Sales & Customer Analysis: Superstore dataset
-- Database: superstore.db (SQLite), table: superstore
-- Main finding: high discounts are linked to losses in region, product and city.

-- 1. How many records are in the data?
SELECT COUNT(*) FROM superstore;

-- 2. Which region has the highest sales?
SELECT Region, ROUND(SUM(Sales), 2) AS Total_Sales
FROM superstore
GROUP BY Region
ORDER BY Total_Sales DESC;

-- 3. Sales vs profit by region
SELECT Region,
       ROUND(SUM(Sales), 2) AS Total_Sales,
       ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore
GROUP BY Region
ORDER BY Total_Profit DESC;

-- 4. Profit margin and average discount by region
SELECT Region,
       ROUND(SUM(Profit) * 100.0 / SUM(Sales), 2) AS Profit_Margin_Pct,
       ROUND(AVG(Discount), 3) AS Avg_Discount
FROM superstore
GROUP BY Region
ORDER BY Profit_Margin_Pct DESC;

-- 5. Which sub-categories make a loss?
SELECT Category,
       "Sub-Category" AS Sub_Category,
       ROUND(SUM(Sales), 2) AS Total_Sales,
       ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore
GROUP BY Category, "Sub-Category"
ORDER BY Total_Profit ASC;

-- 6. Average discount and profit by sub-category
SELECT "Sub-Category" AS Sub_Category,
       ROUND(AVG(Discount), 3) AS Avg_Discount,
       ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore
GROUP BY "Sub-Category"
ORDER BY Avg_Discount DESC;

-- 7. Tables: at which discount level does profit turn negative?
SELECT Discount,
       COUNT(*) AS Orders,
       ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore
WHERE "Sub-Category" = 'Tables'
GROUP BY Discount
ORDER BY Discount;

-- 8. Top 10 cities by sales, with profit
SELECT City, State,
       ROUND(SUM(Sales), 2) AS Total_Sales,
       ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore
GROUP BY City, State
ORDER BY Total_Sales DESC
LIMIT 10;

-- 9. Do the loss-making cities give higher discounts?
SELECT City,
       ROUND(SUM(Sales), 2) AS Total_Sales,
       ROUND(SUM(Profit), 2) AS Total_Profit,
       ROUND(AVG(Discount), 3) AS Avg_Discount
FROM superstore
WHERE City IN ('New York City', 'Los Angeles', 'Seattle',
               'San Francisco', 'Philadelphia', 'Houston', 'Chicago')
GROUP BY City
ORDER BY Total_Profit DESC;