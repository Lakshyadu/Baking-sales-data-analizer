-- ==========================================================
-- MODULE 4 : DEBT & CREDIT ANALYSIS
-- ==========================================================
-- Business Objective:
-- Analyze customer debt exposure and repayment capacity.
-- ==========================================================

--------------------------------------------------------------
-- Q36. Average Bank Loan
--------------------------------------------------------------

SELECT
    ROUND(AVG(Bank_Loans),2) AS Average_Bank_Loan
FROM customer;

--------------------------------------------------------------
-- Q37. Average Credit Card Balance
--------------------------------------------------------------

SELECT
    ROUND(AVG(Credit_Card_Balance),2) AS Average_CC_Balance
FROM customer;

--------------------------------------------------------------
-- Q38. Total Loan Portfolio
--------------------------------------------------------------

SELECT
    ROUND(SUM(Bank_Loans),2) AS Total_Loan_Portfolio
FROM customer;

--------------------------------------------------------------
-- Q39. Total Credit Card Outstanding
--------------------------------------------------------------

SELECT
    ROUND(SUM(Credit_Card_Balance),2) AS Total_CC_Outstanding
FROM customer;

--------------------------------------------------------------
-- Q40. Top 10 Customers by Bank Loan
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Occupation,
    Bank_Loans
FROM customer
ORDER BY Bank_Loans DESC
LIMIT 10;

--------------------------------------------------------------
-- Q41. Top 10 Customers by Credit Card Balance
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Credit_Card_Balance
FROM customer
ORDER BY Credit_Card_Balance DESC
LIMIT 10;

--------------------------------------------------------------
-- Q42. Customers with Debt-to-Income Ratio > 1
--------------------------------------------------------------

SELECT
    Client_ID,
    Name,
    Estimated_Income,
    Debt_to_Income_Ratio
FROM customer
WHERE Debt_to_Income_Ratio > 1
ORDER BY Debt_to_Income_Ratio DESC;

--------------------------------------------------------------
-- Q43. Average Debt-to-Income Ratio
--------------------------------------------------------------

SELECT
    ROUND(AVG(Debt_to_Income_Ratio),2) AS Average_DTI
FROM customer;