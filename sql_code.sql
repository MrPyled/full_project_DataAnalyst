/* ============================================
   1. Select first 100 rows (sample preview)
   ============================================ */
SELECT *
FROM selers_Grok
WHERE "Row ID" < 100;


/* ============================================
   2. Select all data from the table
   ============================================ */
SELECT *
FROM selers_Grok;


/* ============================================
   3. Total sales by Region
   ============================================ */
SELECT Region,
       SUM(Sales) AS total_amount
FROM selers_Grok
GROUP BY Region;


/* ============================================
   4. Orders from the year 2017 only
   ============================================ */
SELECT "Order Date"
FROM selers_Grok
WHERE "Order Date" LIKE '2017%';


/* ============================================
   5. Average sales by Sub-Category
      (Ordered from highest to lowest average sales)
   ============================================ */
SELECT "Sub-Category",
       AVG(Sales) AS avg_sales
FROM selers_Grok
GROUP BY "Sub-Category"
ORDER BY avg_sales DESC;


/* ============================================
   6. Customers with more than 10 orders
   ============================================ */
SELECT "Customer ID",
       COUNT("Order ID") AS count_order
FROM selers_Grok
GROUP BY "Customer ID"
HAVING COUNT("Order ID") > 10;


/* ============================================
   7. Find negative sales (if any)
      + Display total sales (subquery)
   ============================================ */
SELECT *,
       (SELECT SUM(Sales) FROM selers_Grok) AS total_sales
FROM selers_Grok
WHERE Sales < 0;


/* ============================================
   8. Find the month with highest sales
      (Group by month extracted from Order Date)
   ============================================ */
SELECT strftime('%m', "Order Date") AS Month,
       SUM(Sales) AS total_sales
FROM selers_Grok
GROUP BY Month
ORDER BY total_sales DESC
LIMIT 1;


/* ============================================
   9. Compare sales between 2016 and 2017
   ============================================ */
SELECT SUM(Sales) AS sum_2016
FROM selers_Grok
WHERE substr("Order Date", -4) = '2016'

UNION

SELECT SUM(Sales) AS sum_2017
FROM selers_Grok
WHERE substr("Order Date", -4) = '2017';


/* ============================================
   10. Total sales for Technology category
   ============================================ */
SELECT SUM(Sales) AS tech_sales
FROM selers_Grok
WHERE Category = 'Technology';
