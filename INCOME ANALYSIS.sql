-- ==========================================================
-- MODULE 2 : INCOME ANALYSIS
-- ==========================================================
-- Business Objective:
-- Analyze customer income across different segments
-- to identify high-value customers.
-- ==========================================================

--------------------------------------------------------------
-- Q9. Average Estimated Income
--------------------------------------------------------------

SELECT
    ROUND(AVG(Estimated_Income),2) AS Average_Income
FROM customer;

--------------------------------------------------------------
-- Q10. Top 10 Highest Income Customers
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Occupation,
    Estimated_Income
FROM customer
ORDER BY Estimated_Income DESC
LIMIT 10;

--------------------------------------------------------------
-- Q11. Bottom 10 Lowest Income Customers
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Occupation,
    Estimated_Income
FROM customer
ORDER BY Estimated_Income ASC
LIMIT 10;

--------------------------------------------------------------
-- Q12. Average Income by Nationality
--------------------------------------------------------------

SELECT
    Nationality,
    ROUND(AVG(Estimated_Income),2) AS Average_Income
FROM customer
GROUP BY Nationality
ORDER BY Average_Income DESC;

--------------------------------------------------------------
-- Q13. Average Income by Occupation
--------------------------------------------------------------

SELECT
    Occupation,
    ROUND(AVG(Estimated_Income),2) AS Average_Income
FROM customer
GROUP BY Occupation
ORDER BY Average_Income DESC;

--------------------------------------------------------------
-- Q14. Average Income by Loyalty Classification
--------------------------------------------------------------

SELECT
    Loyalty_Classification,
    ROUND(AVG(Estimated_Income),2) AS Average_Income
FROM customer
GROUP BY Loyalty_Classification
ORDER BY Average_Income DESC;

--------------------------------------------------------------
-- Q15. Average Income by Fee Structure
--------------------------------------------------------------

SELECT
    Fee_Structure,
    ROUND(AVG(Estimated_Income),2) AS Average_Income
FROM customer
GROUP BY Fee_Structure
ORDER BY Average_Income DESC;

--------------------------------------------------------------
-- Q16. Top 10 Occupations by Average Income
--------------------------------------------------------------

SELECT
    Occupation,
    COUNT(*) AS Total_Customers,
    ROUND(AVG(Estimated_Income),2) AS Average_Income
FROM customer
GROUP BY Occupation
HAVING COUNT(*) >= 5
ORDER BY Average_Income DESC
LIMIT 10;