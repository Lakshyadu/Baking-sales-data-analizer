-- ==========================================================
-- MODULE 5 : PRODUCT HOLDINGS & CROSS-SELL ANALYSIS
-- ==========================================================
-- Business Objective:
-- Understand product adoption and identify customers
-- who are likely candidates for cross-selling.
-- ==========================================================

--------------------------------------------------------------
-- Q54. Average Products Held
--------------------------------------------------------------

SELECT
    ROUND(AVG(Total_Products_Held),2) AS Avg_Products
FROM customer;

--------------------------------------------------------------
-- Q55. Average Products by Loyalty Tier
--------------------------------------------------------------

SELECT
    Loyalty_Classification,
    ROUND(AVG(Total_Products_Held),2) AS Avg_Products
FROM customer
GROUP BY Loyalty_Classification
ORDER BY Avg_Products DESC;

--------------------------------------------------------------
-- Q56. Average Products by Nationality
--------------------------------------------------------------

SELECT
    Nationality,
    ROUND(AVG(Total_Products_Held),2) AS Avg_Products
FROM customer
GROUP BY Nationality
ORDER BY Avg_Products DESC;

--------------------------------------------------------------
-- Q57. Average Products by Occupation
--------------------------------------------------------------

SELECT
    Occupation,
    ROUND(AVG(Total_Products_Held),2) AS Avg_Products
FROM customer
GROUP BY Occupation
ORDER BY Avg_Products DESC;

--------------------------------------------------------------
-- Q58. Customers Holding Only One Product
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Total_Products_Held
FROM customer
WHERE Total_Products_Held = 1;