-- ==========================================================
-- MODULE 3 : RISK ANALYSIS
-- ==========================================================
-- Business Objective:
-- Analyze customer risk across different segments.
-- ==========================================================

--------------------------------------------------------------
-- Q21. Average Risk Weighting
--------------------------------------------------------------

SELECT
    ROUND(AVG(Risk_Weighting),2) AS Average_Risk
FROM customer;

--------------------------------------------------------------
-- Q22. Risk Distribution
--------------------------------------------------------------

SELECT
    Risk_Weighting,
    COUNT(*) AS Total_Customers
FROM customer
GROUP BY Risk_Weighting
ORDER BY Risk_Weighting;

--------------------------------------------------------------
-- Q23. Average Risk by Nationality
--------------------------------------------------------------

SELECT
    Nationality,
    ROUND(AVG(Risk_Weighting),2) AS Average_Risk
FROM customer
GROUP BY Nationality
ORDER BY Average_Risk DESC;

--------------------------------------------------------------
-- Q24. Average Risk by Occupation
--------------------------------------------------------------

SELECT
    Occupation,
    ROUND(AVG(Risk_Weighting),2) AS Average_Risk
FROM customer
GROUP BY Occupation
ORDER BY Average_Risk DESC;

--------------------------------------------------------------
-- Q25. Average Risk by Loyalty Classification
--------------------------------------------------------------

SELECT
    Loyalty_Classification,
    ROUND(AVG(Risk_Weighting),2) AS Average_Risk
FROM customer
GROUP BY Loyalty_Classification
ORDER BY Average_Risk DESC;

--------------------------------------------------------------
-- Q26. Average Risk by Fee Structure
--------------------------------------------------------------

SELECT
    Fee_Structure,
    ROUND(AVG(Risk_Weighting),2) AS Average_Risk
FROM customer
GROUP BY Fee_Structure
ORDER BY Average_Risk DESC;

--------------------------------------------------------------
-- Q27. Average Risk by Age Band
--------------------------------------------------------------

SELECT
    Age_Band,
    ROUND(AVG(Risk_Weighting),2) AS Average_Risk
FROM customer
GROUP BY Age_Band
ORDER BY Average_Risk DESC;

--------------------------------------------------------------
-- Q28. Top 10 Highest Risk Customers
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Occupation,
    Estimated_Income,
    Risk_Weighting
FROM customer
ORDER BY Risk_Weighting DESC,
         Estimated_Income DESC
LIMIT 10;

--------------------------------------------------------------
-- Q29. Customers with Highest Risk and Lowest Income
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Occupation,
    Estimated_Income,
    Risk_Weighting
FROM customer
WHERE Risk_Weighting=5
ORDER BY Estimated_Income ASC;

--------------------------------------------------------------
-- Q30. High Income but High Risk Customers
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Estimated_Income,
    Risk_Weighting
FROM customer
WHERE Estimated_Income >
(
SELECT AVG(Estimated_Income)
FROM customer
)
AND Risk_Weighting>=4
ORDER BY Estimated_Income DESC;