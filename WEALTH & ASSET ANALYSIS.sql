-- ==========================================================
-- MODULE 7 : WEALTH & ASSET ANALYSIS
-- ==========================================================
-- Business Objective:
-- Analyze customer wealth and identify high-value clients.
-- ==========================================================

--------------------------------------------------------------
-- Q84. Average Total Balance
--------------------------------------------------------------

SELECT
    ROUND(AVG(Total_Balance),2) AS Average_Total_Balance
FROM customer;

--------------------------------------------------------------
-- Q85. Total Bank Deposits
--------------------------------------------------------------

SELECT
    ROUND(SUM(Bank_Deposits),2) AS Total_Bank_Deposits
FROM customer;

--------------------------------------------------------------
-- Q86. Total Savings Account Balance
--------------------------------------------------------------

SELECT
    ROUND(SUM(Saving_Accounts),2) AS Total_Savings
FROM customer;

--------------------------------------------------------------
-- Q87. Total Checking Account Balance
--------------------------------------------------------------

SELECT
    ROUND(SUM(Checking_Accounts),2) AS Total_Checking
FROM customer;

--------------------------------------------------------------
-- Q88. Average Superannuation Savings
--------------------------------------------------------------

SELECT
    ROUND(AVG(Superannuation_Savings),2) AS Avg_Superannuation
FROM customer;