-- ==========================================================
-- MODULE 6 : TENURE & LOYALTY ANALYSIS
-- ==========================================================
-- Business Objective:
-- Analyze customer tenure and loyalty.
-- ==========================================================

--------------------------------------------------------------
-- Q69. Average Customer Tenure
--------------------------------------------------------------

SELECT
    ROUND(AVG(Tenure_Years),2) AS Average_Tenure
FROM customer;

--------------------------------------------------------------
-- Q70. Average Tenure by Loyalty Classification
--------------------------------------------------------------

SELECT
    Loyalty_Classification,
    ROUND(AVG(Tenure_Years),2) AS Avg_Tenure
FROM customer
GROUP BY Loyalty_Classification
ORDER BY Avg_Tenure DESC;

--------------------------------------------------------------
-- Q71. Average Tenure by Nationality
--------------------------------------------------------------

SELECT
    Nationality,
    ROUND(AVG(Tenure_Years),2) AS Avg_Tenure
FROM customer
GROUP BY Nationality
ORDER BY Avg_Tenure DESC;

--------------------------------------------------------------
-- Q72. Average Tenure by Occupation
--------------------------------------------------------------

SELECT
    Occupation,
    ROUND(AVG(Tenure_Years),2) AS Avg_Tenure
FROM customer
GROUP BY Occupation
ORDER BY Avg_Tenure DESC;

--------------------------------------------------------------
-- Q73. Top 10 Longest-Tenure Customers
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Tenure_Years
FROM customer
ORDER BY Tenure_Years DESC
LIMIT 10;