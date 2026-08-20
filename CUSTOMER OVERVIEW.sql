-- ==========================================================
-- MODULE 1 : CUSTOMER OVERVIEW
-- ==========================================================
-- Business Objective:
-- Understand the customer base by demographics,
-- loyalty, occupation, and age.
-- ==========================================================

--------------------------------------------------------------
-- Q1. Total Number of Customers
--------------------------------------------------------------

SELECT
    COUNT(*) AS Total_Customers
FROM customer;

--------------------------------------------------------------
-- Q2. Customers by Nationality
--------------------------------------------------------------

SELECT
    Nationality,
    COUNT(*) AS Total_Customers
FROM customer
GROUP BY Nationality
ORDER BY Total_Customers DESC;

--------------------------------------------------------------
-- Q3. Customers by Loyalty Classification
--------------------------------------------------------------

SELECT
    Loyalty_Classification,
    COUNT(*) AS Total_Customers
FROM customer
GROUP BY Loyalty_Classification
ORDER BY Total_Customers DESC;

--------------------------------------------------------------
-- Q4. Customers by Fee Structure
--------------------------------------------------------------

SELECT
    Fee_Structure,
    COUNT(*) AS Total_Customers
FROM customer
GROUP BY Fee_Structure
ORDER BY Total_Customers DESC;

--------------------------------------------------------------
-- Q5. Customers by Occupation
--------------------------------------------------------------

SELECT
    Occupation,
    COUNT(*) AS Total_Customers
FROM customer
GROUP BY Occupation
ORDER BY Total_Customers DESC;

--------------------------------------------------------------
-- Q6. Average Age
--------------------------------------------------------------

SELECT
    ROUND(AVG(Age),2) AS Average_Age
FROM customer;

--------------------------------------------------------------
-- Q7. Youngest and Oldest Customer
--------------------------------------------------------------

SELECT
    MIN(Age) AS Youngest_Customer,
    MAX(Age) AS Oldest_Customer
FROM customer;

--------------------------------------------------------------
-- Q8. Customer Distribution by Age Band
--------------------------------------------------------------

SELECT
    Age_Band,
    COUNT(*) AS Total_Customers
FROM customer
GROUP BY Age_Band
ORDER BY
CASE
    WHEN Age_Band='18-25' THEN 1
    WHEN Age_Band='26-35' THEN 2
    WHEN Age_Band='36-45' THEN 3
    WHEN Age_Band='46-55' THEN 4
    WHEN Age_Band='56+' THEN 5
END;