-- ==========================================================
-- MODULE 8 : ADVANCED BUSINESS INSIGHTS
-- ==========================================================
-- Business Objective:
-- Generate executive-level insights using CTEs,
-- Window Functions, Subqueries, and Business Logic.
-- ==========================================================

--------------------------------------------------------------
-- Q103. Top 5 Highest Income Customers in Each Nationality
--------------------------------------------------------------

WITH Income_Rank AS
(
    SELECT
        Client_ID,
        Name,
        Nationality,
        Estimated_Income,
        ROW_NUMBER() OVER (
            PARTITION BY Nationality
            ORDER BY Estimated_Income DESC
        ) AS Income_Rank
    FROM customer
)

SELECT *
FROM Income_Rank
WHERE Income_Rank <= 5;

--------------------------------------------------------------
-- Q104. Rank Customers Within Each Loyalty Tier
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Loyalty_Classification,
    Total_Balance,
    RANK() OVER (
        PARTITION BY Loyalty_Classification
        ORDER BY Total_Balance DESC
    ) AS Loyalty_Rank
FROM customer;

--------------------------------------------------------------
-- Q105. Running Total of Deposits
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Bank_Deposits,
    SUM(Bank_Deposits) OVER (
        ORDER BY Bank_Deposits DESC
    ) AS Running_Total_Deposits
FROM customer;

--------------------------------------------------------------
-- Q106. Income Quartiles (NTILE)
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Estimated_Income,
    NTILE(4) OVER (
        ORDER BY Estimated_Income DESC
    ) AS Income_Quartile
FROM customer;

--------------------------------------------------------------
-- Q107. High Income + High Risk Customers (CTE)
--------------------------------------------------------------

WITH High_Value AS
(
    SELECT *
    FROM customer
    WHERE Estimated_Income >
    (
        SELECT AVG(Estimated_Income)
        FROM customer
    )
    AND Risk_Weighting >= 4
)

SELECT *
FROM High_Value
ORDER BY Estimated_Income DESC;

--------------------------------------------------------------
-- Q108. Wealth Ranking
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Total_Balance,
    DENSE_RANK() OVER (
        ORDER BY Total_Balance DESC
    ) AS Wealth_Rank
FROM customer;

--------------------------------------------------------------
-- Q109. Loyalty Tier Performance
--------------------------------------------------------------

SELECT
    Loyalty_Classification,
    ROUND(AVG(Total_Balance),2) AS Avg_Balance,
    ROUND(AVG(Estimated_Income),2) AS Avg_Income,
    COUNT(*) AS Customers
FROM customer
GROUP BY Loyalty_Classification
ORDER BY Avg_Balance DESC;

--------------------------------------------------------------
-- Q110. Occupation with Highest Cross-Sell Opportunity
--------------------------------------------------------------

SELECT
    Occupation,
    COUNT(*) AS Cross_Sell_Customers
FROM customer
WHERE Total_Products_Held <= 2
GROUP BY Occupation
ORDER BY Cross_Sell_Customers DESC;

--------------------------------------------------------------
-- Q111. Nationality with Highest Risk Exposure
--------------------------------------------------------------

SELECT
    Nationality,
    ROUND(AVG(Risk_Weighting),2) AS Avg_Risk,
    ROUND(SUM(Bank_Loans),2) AS Loan_Exposure
FROM customer
GROUP BY Nationality
ORDER BY Loan_Exposure DESC;

--------------------------------------------------------------
-- Q112. High Balance but Low Loyalty Customers
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Loyalty_Classification,
    Total_Balance
FROM customer
WHERE Loyalty_Classification IN ('Silver','Jade')
AND Total_Balance >
(
    SELECT AVG(Total_Balance)
    FROM customer
)
ORDER BY Total_Balance DESC;

--------------------------------------------------------------
-- Q113. Long-Term Customers Needing Cross-Sell
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Tenure_Years,
    Total_Products_Held
FROM customer
WHERE Tenure_Years >
(
    SELECT AVG(Tenure_Years)
    FROM customer
)
AND Total_Products_Held <= 2
ORDER BY Tenure_Years DESC;

--------------------------------------------------------------
-- Q114. High Risk Customers with Low Income
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Estimated_Income,
    Risk_Weighting
FROM customer
WHERE Risk_Weighting >= 4
AND Estimated_Income <
(
    SELECT AVG(Estimated_Income)
    FROM customer
)
ORDER BY Estimated_Income;

--------------------------------------------------------------
-- Q115. VIP Customers
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Total_Balance,
    Estimated_Income,
    Total_Products_Held,
    Loyalty_Classification
FROM customer
WHERE Total_Balance >
(
    SELECT AVG(Total_Balance)
    FROM customer
)
AND Estimated_Income >
(
    SELECT AVG(Estimated_Income)
    FROM customer
)
AND Total_Products_Held >= 4
ORDER BY Total_Balance DESC;

--------------------------------------------------------------
-- Q116. Customers Likely to Churn
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Tenure_Years,
    Loyalty_Classification,
    Total_Products_Held
FROM customer
WHERE Tenure_Years > 5
AND Total_Products_Held <= 2
AND Loyalty_Classification IN ('Silver','Jade');

--------------------------------------------------------------
-- Q117. Fee Structure Alignment
--------------------------------------------------------------

SELECT
    Fee_Structure,
    ROUND(AVG(Estimated_Income),2) AS Avg_Income,
    ROUND(AVG(Total_Balance),2) AS Avg_Balance,
    ROUND(AVG(Risk_Weighting),2) AS Avg_Risk,
    COUNT(*) AS Customers
FROM customer
GROUP BY Fee_Structure;

--------------------------------------------------------------
-- Q118. Executive Summary by Loyalty Tier
--------------------------------------------------------------

SELECT
    Loyalty_Classification,
    COUNT(*) AS Customers,
    ROUND(AVG(Estimated_Income),2) AS Avg_Income,
    ROUND(AVG(Total_Balance),2) AS Avg_Balance,
    ROUND(AVG(Risk_Weighting),2) AS Avg_Risk,
    ROUND(AVG(Total_Products_Held),2) AS Avg_Products,
    ROUND(AVG(Debt_to_Income_Ratio),2) AS Avg_DTI
FROM customer
GROUP BY Loyalty_Classification
ORDER BY Avg_Balance DESC;