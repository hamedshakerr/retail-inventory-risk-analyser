# Retail Inventory Risk Analyser

## Project Overview

This project analyzes more than 1 million retail transactions from the Online Retail II dataset and identifies products with unstable demand patterns that may be at risk of stockouts or overstocking.

The project uses Python, Pandas, and NumPy to clean transactional data, aggregate daily sales, and calculate a custom demand volatility score based on sales variability and trend analysis.

## Dataset

Source: Online Retail II (UCI Machine Learning Repository)

* 1,067,371 transaction records
* UK-based online retailer
* Transactions from 2009–2011

## Data Cleaning

The following records were removed:

* Cancelled invoices
* Negative quantities (returns/corrections)
* Zero or negative prices

Rows reduced from 1,067,371 to 1,041,670 valid sales records.

## Methodology

Daily sales were aggregated by product (StockCode).

A custom risk score was created using:

Risk Score = 0.6 × Coefficient of Variation + 0.4 × Trend Magnitude

Where:

* Coefficient of Variation = Standard Deviation / Mean Sales
* Trend Magnitude is calculated using NumPy's polyfit()

Products with fewer than 10 sales observations were excluded.

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib

## Outputs

* Top 20 at-risk products
* Demand trend visualization
* Risk score distribution analysis

## Key Skills Demonstrated

* Data Cleaning
* Exploratory Data Analysis
* Feature Engineering
* Custom Metric Development
* Data Visualization
* Statistical Analysis
