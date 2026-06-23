import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df = pd.read_csv("online_retail_II.csv")

print("Original rows:", len(df))

df_clean = df[~df["Invoice"].str.startswith("C")]
df_clean = df_clean[df_clean["Quantity"] > 0]
df_clean = df_clean[df_clean["Price"] > 0]

print("Cleaned rows:", len(df_clean))

df_clean["InvoiceDate"] = pd.to_datetime(df_clean["InvoiceDate"])

daily_sales = (
    df_clean
    .groupby([
        "StockCode",
        pd.Grouper(key="InvoiceDate", freq="D")
    ])["Quantity"]
    .sum()
    .reset_index()
)

def demand_volatility_score(sales_series):
    if len(sales_series) < 10:
        return np.nan

    mean_sales = np.mean(sales_series)
    std_sales = np.std(sales_series)

    cv = std_sales / mean_sales if mean_sales > 0 else 0

    trend = np.polyfit(
        range(len(sales_series)),
        sales_series,
        1
    )[0]

    score = cv * 0.6 + abs(trend) * 0.4

    return round(score, 3)

risk_scores = (
    daily_sales
    .groupby("StockCode")["Quantity"]
    .apply(demand_volatility_score)
)

risk_table = risk_scores.reset_index()
risk_table.columns = ["StockCode", "RiskScore"]
risk_table = risk_table.dropna()

products = (
    df_clean[["StockCode", "Description"]]
    .drop_duplicates(subset="StockCode")
)

risk_table = risk_table.merge(
    products,
    on="StockCode",
    how="left"
)

top_20 = (
    risk_table
    .sort_values("RiskScore", ascending=False)
    .head(20)
)

print("\nTop 20 At-Risk Products:")
print(top_20)

top_20.to_csv("top_20_inventory_risk.csv", index=False)

print("\nSaved file: top_20_inventory_risk.csv")
###########################################################33
#visualizatoin now
plt.figure(figsize=(12, 8))

plt.barh(
    top_20["Description"],
    top_20["RiskScore"]
)

plt.xlabel("Risk Score")
plt.ylabel("Product")
plt.title("Top 20 At-Risk Products")

plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("top_20_risk_products.png")
plt.show()


top_product = top_20.iloc[0]["StockCode"]

product_sales = daily_sales[
    daily_sales["StockCode"] == top_product
]

plt.figure(figsize=(12, 6))

plt.plot(
    product_sales["InvoiceDate"],
    product_sales["Quantity"]
)

plt.xlabel("Date")
plt.ylabel("Units Sold")
plt.title(f"Demand Trend for Highest-Risk Product: {top_product}")

plt.tight_layout()
plt.savefig("highest_risk_product_trend.png")
plt.show()


plt.figure(figsize=(10, 6))

plt.hist(
    risk_table["RiskScore"],
    bins=30
)

plt.xlabel("Risk Score")
plt.ylabel("Number of Products")
plt.title("Distribution of Product Risk Scores")

plt.tight_layout()
plt.savefig("risk_score_distribution.png")
plt.show()

print("\nSaved charts:")
print("top_20_risk_products.png")
print("highest_risk_product_trend.png")
print("risk_score_distribution.png")