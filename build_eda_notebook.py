import json
from pathlib import Path


def md(source):
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": source.strip().splitlines(True),
    }


def code(source):
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": source.strip().splitlines(True),
    }


cells = [
    md(
        r"""
# Banking Customer Analytics - Exploratory Data Analysis

This notebook explores the cleaned banking customer dataset and turns it into business insights.

The cleaning and feature engineering are already completed in `preprocessing.ipynb`, so this notebook focuses only on EDA.

**Business objective**

Understand customer demographics, income, risk, debt, product holdings, tenure, wealth, and relationships between important variables. These findings can later support Power BI dashboards, reporting, segmentation, cross-sell planning, and risk monitoring.
"""
    ),
    md(
        r"""
## 1. Load Libraries and Dataset

We start by importing the required Python libraries and loading `Banking_cleaned.csv`.
The notebook uses `pandas`, `numpy`, `matplotlib`, and `seaborn` when available.
"""
    ),
    code(
        r"""
from pathlib import Path
import warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

try:
    import seaborn as sns
    HAS_SEABORN = True
    sns.set_theme(style="whitegrid", palette="Set2")
except ImportError:
    HAS_SEABORN = False
    plt.style.use("ggplot")
    print("Seaborn is not installed. The notebook will use matplotlib fallback charts.")

try:
    from IPython.display import display
except ImportError:
    display = print

warnings.filterwarnings("ignore")
pd.set_option("display.max_columns", None)
pd.set_option("display.max_rows", 100)
pd.set_option("display.float_format", "{:,.2f}".format)

DATA_PATH = Path("Banking_cleaned.csv")
df = pd.read_csv(DATA_PATH)

if "joined_bank" in df.columns:
    df["joined_bank"] = pd.to_datetime(df["joined_bank"], errors="coerce")

print(f"Dataset loaded successfully from: {DATA_PATH}")
print(f"Rows: {df.shape[0]:,}")
print(f"Columns: {df.shape[1]:,}")
display(df.head())
"""
    ),
    md(
        r"""
## 2. Prepare EDA-Friendly Fields

The cleaned dataset already contains most engineered fields. For EDA, we add a few analysis-friendly fields if they are not already present:

- `total_balance`: total customer deposit/account balance used for wealth analysis.
- `total_products_held`: approximate count of products used by each customer.
- `age_band`: readable age segment for business grouping.

These are analysis fields, not preprocessing corrections.
"""
    ),
    code(
        r"""
def first_existing(columns):
    for col in columns:
        if col in df.columns:
            return col
    return None

balance_components = [
    "bank_deposits",
    "checking_accounts",
    "saving_accounts",
    "foreign_currency_account",
]

if "total_balance" not in df.columns:
    available_balance_components = [col for col in balance_components if col in df.columns]
    df["total_balance"] = df[available_balance_components].sum(axis=1)

product_signal_cols = [
    "bank_deposits",
    "checking_accounts",
    "saving_accounts",
    "foreign_currency_account",
    "business_lending",
    "bank_loans",
    "credit_card_balance",
    "amount_of_credit_cards",
    "properties_owned",
]

if "total_products_held" not in df.columns:
    available_product_cols = [col for col in product_signal_cols if col in df.columns]
    df["total_products_held"] = (df[available_product_cols].fillna(0) > 0).sum(axis=1)

if "age_band" not in df.columns:
    if "age_group" in df.columns:
        df["age_band"] = df["age_group"]
    else:
        df["age_band"] = pd.cut(
            df["age"],
            bins=[0, 30, 40, 50, 60, np.inf],
            labels=["18-30", "30-40", "40-50", "50-60", "60+"],
        )

print("EDA helper fields ready:")
display(df[["total_balance", "total_products_held", "age_band"]].head())
"""
    ),
    md(
        r"""
## 3. Dataset Overview

This section checks the basic shape, columns, data types, missing values, duplicates, and important category counts. This helps confirm that the cleaned dataset is ready for analysis.
"""
    ),
    code(
        r"""
print("Dataset shape")
print(f"Rows: {df.shape[0]:,}, Columns: {df.shape[1]:,}")

print("\nColumn names")
display(pd.DataFrame({"column": df.columns}))

print("\nData types")
display(df.dtypes.reset_index().rename(columns={"index": "column", 0: "dtype"}))

print("\nNumeric summary")
display(df.describe(include=[np.number]).T)

print("\nCategorical summary")
display(df.describe(include=["object", "category", "datetime"]).T)

print("\nMissing values")
missing = (
    df.isna()
    .sum()
    .reset_index()
    .rename(columns={"index": "column", 0: "missing_count"})
)
missing["missing_percent"] = (missing["missing_count"] / len(df) * 100).round(2)
display(missing.sort_values("missing_count", ascending=False).head(20))

duplicate_count = df.duplicated().sum()
print(f"\nDuplicate full rows: {duplicate_count:,}")

key_categorical_cols = [
    "nationality",
    "occupation",
    "loyalty_classification",
    "fee_structure",
    "age_band",
    "gender_id",
    "brid",
    "iaid",
]

for col in key_categorical_cols:
    if col in df.columns:
        print(f"\nTop values for {col}:")
        display(df[col].value_counts(dropna=False).head(10).to_frame("count"))
"""
    ),
    md(
        r"""
**Dataset overview interpretation**

The dataset has one row per customer after preprocessing. The overview checks whether the cleaned file still contains missing values, duplicated rows, or unexpected category values. This is the foundation for the rest of the EDA.
"""
    ),
    md(
        r"""
## 4. Helper Functions for EDA

The functions below keep charts consistent and readable. They also print simple numeric summaries after important charts.
"""
    ),
    code(
        r"""
def format_title(text):
    return text.replace("_", " ").title()


def finish_plot(xlabel=None, ylabel=None, rotate=False):
    if xlabel:
        plt.xlabel(xlabel)
    if ylabel:
        plt.ylabel(ylabel)
    if rotate:
        plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()
    plt.close()


def numeric_summary(col):
    if col not in df.columns:
        print(f"{col} not found.")
        return
    s = df[col].dropna()
    if s.empty:
        print(f"{col} has no available values.")
        return
    summary = {
        "count": s.count(),
        "mean": s.mean(),
        "median": s.median(),
        "min": s.min(),
        "max": s.max(),
        "skew": s.skew(),
    }
    display(pd.DataFrame([summary], index=[col]).round(2))
    if summary["skew"] > 1:
        print(f"Interpretation: {format_title(col)} is right-skewed, meaning most customers are lower-to-middle while a smaller group has very high values.")
    elif summary["skew"] < -1:
        print(f"Interpretation: {format_title(col)} is left-skewed.")
    else:
        print(f"Interpretation: {format_title(col)} is relatively balanced compared with highly skewed financial fields.")


def hist_plot(col, title=None, bins=30):
    if col not in df.columns:
        print(f"{col} not found.")
        return
    plt.figure(figsize=(10, 5))
    if HAS_SEABORN:
        sns.histplot(data=df, x=col, bins=bins, kde=True)
    else:
        plt.hist(df[col].dropna(), bins=bins, edgecolor="black")
    plt.title(title or f"Distribution of {format_title(col)}")
    finish_plot(format_title(col), "Customer Count")
    numeric_summary(col)


def count_plot(col, title=None, top_n=None):
    if col not in df.columns:
        print(f"{col} not found.")
        return
    counts = df[col].fillna("Missing").value_counts().head(top_n)
    plt.figure(figsize=(10, 5))
    if HAS_SEABORN:
        sns.barplot(x=counts.index.astype(str), y=counts.values)
    else:
        plt.bar(counts.index.astype(str), counts.values)
    plt.title(title or f"Customer Count by {format_title(col)}")
    finish_plot(format_title(col), "Customer Count", rotate=True)
    display(counts.to_frame("customer_count"))
    print(f"Interpretation: The largest segment is '{counts.index[0]}' with {counts.iloc[0]:,} customers.")


def mean_bar(group_col, value_col, title=None, top_n=12):
    if group_col not in df.columns or value_col not in df.columns:
        print(f"Missing column for chart: {group_col} or {value_col}")
        return
    grouped = (
        df.groupby(group_col, dropna=False)[value_col]
        .mean()
        .sort_values(ascending=False)
        .head(top_n)
    )
    plt.figure(figsize=(10, 5))
    if HAS_SEABORN:
        sns.barplot(x=grouped.index.astype(str), y=grouped.values)
    else:
        plt.bar(grouped.index.astype(str), grouped.values)
    plt.title(title or f"Average {format_title(value_col)} by {format_title(group_col)}")
    finish_plot(format_title(group_col), f"Average {format_title(value_col)}", rotate=True)
    display(grouped.to_frame(f"avg_{value_col}").round(2))
    print(f"Interpretation: '{grouped.index[0]}' has the highest average {format_title(value_col)} among the displayed groups.")


def box_plot(group_col, value_col, title=None, top_n=10):
    if group_col not in df.columns or value_col not in df.columns:
        print(f"Missing column for chart: {group_col} or {value_col}")
        return
    top_groups = df[group_col].value_counts().head(top_n).index
    plot_data = df[df[group_col].isin(top_groups)]
    plt.figure(figsize=(11, 5))
    if HAS_SEABORN:
        sns.boxplot(data=plot_data, x=group_col, y=value_col)
    else:
        plot_data.boxplot(column=value_col, by=group_col, rot=45)
        plt.suptitle("")
    plt.title(title or f"{format_title(value_col)} by {format_title(group_col)}")
    finish_plot(format_title(group_col), format_title(value_col), rotate=True)
    print(f"Interpretation: This boxplot compares spread and outliers for {format_title(value_col)} across {format_title(group_col)} groups.")


def scatter_plot(x_col, y_col, title=None):
    if x_col not in df.columns or y_col not in df.columns:
        print(f"Missing column for chart: {x_col} or {y_col}")
        return
    plt.figure(figsize=(9, 5))
    if HAS_SEABORN:
        sns.scatterplot(data=df, x=x_col, y=y_col, alpha=0.55)
    else:
        plt.scatter(df[x_col], df[y_col], alpha=0.55)
    plt.title(title or f"{format_title(y_col)} vs {format_title(x_col)}")
    finish_plot(format_title(x_col), format_title(y_col))
    corr = df[[x_col, y_col]].corr().iloc[0, 1]
    print(f"Interpretation: The correlation between {format_title(x_col)} and {format_title(y_col)} is {corr:.2f}.")
"""
    ),
    md(
        r"""
## 5. Univariate Analysis

Univariate analysis studies one variable at a time. It helps us understand the spread, concentration, skewness, and possible outliers in important customer measures.
"""
    ),
    code(
        r"""
univariate_columns = [
    "age",
    "estimated_income",
    "risk_weighting",
    "total_balance",
    "debt_to_income",
    "total_products_held",
    "tenure_years",
    "superannuation_savings",
    "properties_owned",
]

for col in univariate_columns:
    print("\n" + "=" * 80)
    print(format_title(col))
    hist_plot(col)
"""
    ),
    md(
        r"""
**Univariate interpretation**

These charts show the basic profile of customers. Financial fields are usually skewed because a smaller group of customers owns much larger balances, income, or debt. These high-value customers are important for wealth management and credit monitoring.
"""
    ),
    md(
        r"""
## 6. Categorical Analysis

Categorical analysis shows how customers are distributed across groups such as nationality, occupation, loyalty tier, fee structure, age band, branch/relationship IDs, and gender ID.
"""
    ),
    code(
        r"""
categorical_columns = [
    "nationality",
    "loyalty_classification",
    "fee_structure",
    "age_band",
    "gender_id",
    "brid",
    "iaid",
]

for col in categorical_columns:
    print("\n" + "=" * 80)
    print(format_title(col))
    count_plot(col)

if "occupation" in df.columns:
    print("\n" + "=" * 80)
    print("Top Occupations")
    count_plot("occupation", top_n=15)
"""
    ),
    md(
        r"""
**Categorical interpretation**

The largest categories show where the bank has the strongest customer base. Smaller categories may still be valuable if they have high income, high wealth, or high product adoption.
"""
    ),
    md(
        r"""
## 7. Customer Segmentation Analysis

This section answers: **What type of customers does the bank have?**

We compare customer counts across age band, nationality, occupation, loyalty tier, and fee structure.
"""
    ),
    code(
        r"""
segmentation_cols = ["age_band", "nationality", "occupation", "loyalty_classification", "fee_structure"]

for col in segmentation_cols:
    print("\n" + "=" * 80)
    print(f"Customer segmentation by {format_title(col)}")
    count_plot(col, top_n=15 if col == "occupation" else None)
"""
    ),
    md(
        r"""
**Segmentation interpretation**

This view helps the bank understand which groups dominate the customer base. It is useful for campaign design, branch strategy, customer service planning, and targeted product offers.
"""
    ),
    md(
        r"""
## 8. Income Analysis

Income analysis helps identify high-value customer groups and whether income aligns with loyalty tier, fee structure, occupation, nationality, and age band.
"""
    ),
    code(
        r"""
hist_plot("estimated_income", "Estimated Income Distribution")

for group_col in ["nationality", "occupation", "loyalty_classification", "fee_structure", "age_band"]:
    print("\n" + "=" * 80)
    print(f"Income by {format_title(group_col)}")
    mean_bar(group_col, "estimated_income", top_n=15 if group_col == "occupation" else 12)

box_plot("loyalty_classification", "estimated_income", "Income Spread by Loyalty Tier")
box_plot("nationality", "estimated_income", "Income Spread by Nationality")
"""
    ),
    md(
        r"""
**Income interpretation**

The income charts show which customer groups have stronger earning power. If high-income customers are concentrated in specific loyalty tiers or fee structures, the bank can use those groups for premium product targeting.
"""
    ),
    md(
        r"""
## 9. Risk Analysis

Risk analysis checks how `risk_weighting` varies across customer groups and whether higher income is connected with lower or higher risk.
"""
    ),
    code(
        r"""
hist_plot("risk_weighting", "Risk Weighting Distribution", bins=10)

for group_col in ["nationality", "occupation", "loyalty_classification", "fee_structure", "age_band"]:
    print("\n" + "=" * 80)
    print(f"Risk by {format_title(group_col)}")
    mean_bar(group_col, "risk_weighting", top_n=15 if group_col == "occupation" else 12)

box_plot("loyalty_classification", "risk_weighting", "Risk Spread by Loyalty Tier")
scatter_plot("estimated_income", "risk_weighting", "Estimated Income vs Risk Weighting")
"""
    ),
    md(
        r"""
**Risk interpretation**

Risk should be compared with income, loyalty, and customer segment. A high-income customer is not automatically low risk. Segments with higher average risk may need closer credit monitoring.
"""
    ),
    md(
        r"""
## 10. Debt and Credit Analysis

This section studies bank loans, credit card balances, and debt-to-income ratio. It helps identify over-leveraged customers and segments that may need closer credit review.
"""
    ),
    code(
        r"""
for col in ["bank_loans", "credit_card_balance", "debt_to_income"]:
    print("\n" + "=" * 80)
    hist_plot(col)

for group_col in ["occupation", "nationality", "loyalty_classification"]:
    print("\n" + "=" * 80)
    print(f"Debt-to-income by {format_title(group_col)}")
    mean_bar(group_col, "debt_to_income", top_n=15 if group_col == "occupation" else 12)

scatter_plot("estimated_income", "debt_to_income", "Income vs Debt-to-Income Ratio")
scatter_plot("estimated_income", "bank_loans", "Income vs Bank Loans")
box_plot("occupation", "debt_to_income", "DTI Spread by Top Occupations", top_n=10)
box_plot("loyalty_classification", "debt_to_income", "DTI Spread by Loyalty Tier")

print("\nCustomers with highest debt exposure")
debt_cols = ["client_id", "name", "estimated_income", "bank_loans", "credit_card_balance", "total_liabilities", "debt_to_income", "loyalty_classification"]
display(df[[col for col in debt_cols if col in df.columns]].sort_values("total_liabilities", ascending=False).head(10))

high_dti = df[df["debt_to_income"] > 1]
print(f"\nCustomers with DTI greater than 1: {len(high_dti):,} ({len(high_dti) / len(df) * 100:.2f}%)")
display(high_dti[[col for col in debt_cols if col in high_dti.columns]].sort_values("debt_to_income", ascending=False).head(10))
"""
    ),
    md(
        r"""
**Debt and credit interpretation**

Customers with high debt-to-income ratios may be over-leveraged. These customers can still be profitable, but they deserve closer monitoring before offering more credit products.
"""
    ),
    md(
        r"""
## 11. Product Holding and Cross-Sell Analysis

This section studies how many products customers hold and where cross-sell opportunities may exist.
"""
    ),
    code(
        r"""
hist_plot("total_products_held", "Distribution of Total Products Held", bins=10)

for group_col in ["loyalty_classification", "nationality", "occupation", "fee_structure"]:
    print("\n" + "=" * 80)
    print(f"Product adoption by {format_title(group_col)}")
    mean_bar(group_col, "total_products_held", top_n=15 if group_col == "occupation" else 12)

low_product_customers = df[df["total_products_held"] <= df["total_products_held"].quantile(0.25)]
high_product_customers = df[df["total_products_held"] >= df["total_products_held"].quantile(0.75)]

print(f"Low product adoption customers: {len(low_product_customers):,}")
print(f"High product adoption customers: {len(high_product_customers):,}")

scatter_plot("total_products_held", "total_balance", "Total Products Held vs Total Balance")
"""
    ),
    md(
        r"""
**Product interpretation**

Customers with low product adoption are cross-sell opportunities. If loyal or wealthy customers still hold few products, the bank may be missing relationship-deepening opportunities.
"""
    ),
    md(
        r"""
## 12. Tenure Analysis

Tenure analysis checks whether long-term customers are more valuable, more loyal, less risky, or more likely to use more products.
"""
    ),
    code(
        r"""
hist_plot("tenure_years", "Tenure Years Distribution")

for group_col in ["loyalty_classification", "nationality", "occupation"]:
    print("\n" + "=" * 80)
    print(f"Tenure by {format_title(group_col)}")
    mean_bar(group_col, "tenure_years", top_n=15 if group_col == "occupation" else 12)

scatter_plot("tenure_years", "total_products_held", "Tenure vs Product Adoption")
scatter_plot("tenure_years", "total_balance", "Tenure vs Total Balance")
scatter_plot("tenure_years", "risk_weighting", "Tenure vs Risk Weighting")
"""
    ),
    md(
        r"""
**Tenure interpretation**

If long-tenure customers also have higher balances or more products, tenure is linked to customer value. If not, the bank may need better engagement programs for older relationships.
"""
    ),
    md(
        r"""
## 13. Wealth and Asset Analysis

This section studies balances, superannuation savings, properties owned, deposits, accounts, foreign currency, and business lending.
"""
    ),
    code(
        r"""
wealth_columns = [
    "total_balance",
    "superannuation_savings",
    "properties_owned",
    "bank_deposits",
    "checking_accounts",
    "saving_accounts",
    "foreign_currency_account",
    "business_lending",
]

for col in wealth_columns:
    print("\n" + "=" * 80)
    hist_plot(col)

for group_col in ["loyalty_classification", "occupation", "nationality"]:
    print("\n" + "=" * 80)
    print(f"Total balance by {format_title(group_col)}")
    mean_bar(group_col, "total_balance", top_n=15 if group_col == "occupation" else 12)

mean_bar("loyalty_classification", "properties_owned", "Average Properties Owned by Loyalty Tier")
mean_bar("loyalty_classification", "superannuation_savings", "Average Superannuation Savings by Loyalty Tier")
box_plot("loyalty_classification", "total_balance", "Total Balance Spread by Loyalty Tier")
scatter_plot("estimated_income", "total_balance", "Estimated Income vs Total Balance")
"""
    ),
    md(
        r"""
**Wealth interpretation**

Wealth analysis shows which segments hold the most value for the bank. Loyalty tiers should ideally align with balance, savings, and asset ownership, but the data may reveal gaps.
"""
    ),
    md(
        r"""
## 14. Correlation Analysis

Correlation analysis measures how numeric variables move together. It does not prove causation, but it helps discover useful relationships.
"""
    ),
    code(
        r"""
selected_corr_cols = [
    "estimated_income",
    "total_balance",
    "bank_deposits",
    "properties_owned",
    "debt_to_income",
    "risk_weighting",
    "total_products_held",
    "tenure_years",
    "bank_loans",
    "credit_card_balance",
    "superannuation_savings",
]

selected_corr_cols = [col for col in selected_corr_cols if col in df.columns]
corr = df[selected_corr_cols].corr()

plt.figure(figsize=(12, 8))
if HAS_SEABORN:
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0)
else:
    plt.imshow(corr, cmap="coolwarm", aspect="auto")
    plt.colorbar()
    plt.xticks(range(len(corr.columns)), corr.columns, rotation=45, ha="right")
    plt.yticks(range(len(corr.index)), corr.index)
plt.title("Correlation Heatmap of Key Numeric Variables")
plt.tight_layout()
plt.show()
plt.close()

print("Strongest absolute correlations")
corr_pairs = (
    corr.where(np.triu(np.ones(corr.shape), k=1).astype(bool))
    .stack()
    .reset_index()
)
corr_pairs.columns = ["variable_1", "variable_2", "correlation"]
corr_pairs["abs_correlation"] = corr_pairs["correlation"].abs()
display(corr_pairs.sort_values("abs_correlation", ascending=False).head(10))
"""
    ),
    md(
        r"""
**Correlation interpretation**

Strong positive correlations show variables that increase together. Weak correlations show that two variables do not have a simple linear relationship. Surprising weak relationships can be useful because they challenge business assumptions.
"""
    ),
    md(
        r"""
## 15. Outlier Analysis

Outliers are unusual values. In banking, outliers can be data issues, but they can also be very important high-value or high-risk customers.
"""
    ),
    code(
        r"""
outlier_cols = [
    "age",
    "estimated_income",
    "risk_weighting",
    "bank_loans",
    "credit_card_balance",
    "total_balance",
    "debt_to_income",
]

def iqr_outlier_summary(col):
    s = df[col].dropna()
    q1 = s.quantile(0.25)
    q3 = s.quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    outliers = df[(df[col] < lower) | (df[col] > upper)]
    return {
        "column": col,
        "lower_bound": lower,
        "upper_bound": upper,
        "outlier_count": len(outliers),
        "outlier_percent": len(outliers) / len(df) * 100,
    }

outlier_summary = pd.DataFrame([iqr_outlier_summary(col) for col in outlier_cols if col in df.columns])
display(outlier_summary.round(2))

for col in outlier_cols:
    if col not in df.columns:
        continue
    plt.figure(figsize=(10, 3))
    if HAS_SEABORN:
        sns.boxplot(x=df[col])
    else:
        plt.boxplot(df[col].dropna(), vert=False)
    plt.title(f"Outlier Check: {format_title(col)}")
    finish_plot(format_title(col))
"""
    ),
    md(
        r"""
**Outlier interpretation**

Outliers in income, balances, loans, or debt-to-income ratio should not be removed automatically. They may represent premium customers, business customers, or customers needing credit review.
"""
    ),
    md(
        r"""
## 16. Final Business Insights and Recommendations

The code below generates data-driven summary points from the EDA. These are written in simple business language for reporting.
"""
    ),
    code(
        r"""
insights = []
recommendations = []

largest_nationality = df["nationality"].value_counts().idxmax() if "nationality" in df.columns else None
largest_loyalty = df["loyalty_classification"].value_counts().idxmax() if "loyalty_classification" in df.columns else None
highest_income_tier = df.groupby("loyalty_classification")["estimated_income"].mean().idxmax()
highest_balance_tier = df.groupby("loyalty_classification")["total_balance"].mean().idxmax()
highest_risk_tier = df.groupby("loyalty_classification")["risk_weighting"].mean().idxmax()
avg_products = df["total_products_held"].mean()
high_dti_share = (df["debt_to_income"] > 1).mean() * 100

if largest_nationality:
    insights.append(f"The largest nationality segment is {largest_nationality}, which is the bank's biggest customer base.")
if largest_loyalty:
    insights.append(f"The largest loyalty tier is {largest_loyalty}, showing where most relationship volume currently sits.")
insights.append(f"The highest average income appears in the {highest_income_tier} loyalty tier.")
insights.append(f"The highest average total balance appears in the {highest_balance_tier} loyalty tier.")
insights.append(f"The highest average risk weighting appears in the {highest_risk_tier} loyalty tier.")
insights.append(f"Customers hold an average of {avg_products:.1f} product relationships.")
insights.append(f"{high_dti_share:.1f}% of customers have debt-to-income ratio greater than 1.")

recommendations.append("Target low-product customers with simple cross-sell campaigns, especially if they already have high income or high balances.")
recommendations.append("Review high debt-to-income customers before offering additional credit products.")
recommendations.append("Compare loyalty tiers against actual balances and income to find under-recognized valuable customers.")
recommendations.append("Use occupation and nationality segments to design focused marketing and risk monitoring strategies.")
recommendations.append("Track long-tenure customers with low product adoption because they may be good relationship-deepening opportunities.")

print("Key Findings")
for i, item in enumerate(insights, start=1):
    print(f"{i}. {item}")

print("\nBusiness Recommendations")
for i, item in enumerate(recommendations, start=1):
    print(f"{i}. {item}")
"""
    ),
    md(
        r"""
## 17. Conclusion

This EDA notebook gives a complete business view of the banking customer base. It covers demographics, segmentation, income, risk, debt, product adoption, tenure, wealth, correlations, and outliers.

The main output of this notebook is insight, not another cleaned dataset. The findings can be used as the foundation for SQL analysis, Power BI dashboards, and business reporting.
"""
    ),
]

notebook = {
    "cells": cells,
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3",
        },
        "language_info": {
            "name": "python",
            "version": "3.12",
            "mimetype": "text/x-python",
            "codemirror_mode": {"name": "ipython", "version": 3},
            "pygments_lexer": "ipython3",
            "nbconvert_exporter": "python",
            "file_extension": ".py",
        },
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}

Path("EDA.ipynb").write_text(json.dumps(notebook, indent=1), encoding="utf-8")
print("Created EDA.ipynb")
