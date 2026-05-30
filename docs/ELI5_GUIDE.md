# ELI5 Guide: What You Are Building and Why

This project is like becoming the store manager of a big online shop.

You are given many messy notebooks:

- one notebook for customers
- one notebook for orders
- one notebook for payments
- one notebook for reviews
- one notebook for products

Your job is to connect the notebooks and answer business questions.

## Step 1: Put Raw Data in `data/raw`

Goal: keep the original files untouched.

Why: in real work, you should never destroy the original data. If you make a mistake while cleaning, you can always go back to the raw files.

Think of it like keeping the original receipt before making a summary.

## Step 2: Load CSV Files Into SQLite

Goal: turn separate CSV files into database tables.

Why: SQL is good for asking business questions from multiple tables.

Example:

The orders table knows `order_id`.
The payments table also knows `order_id`.

SQL lets us connect them using that shared ID.

## Step 3: Write SQL Questions

Goal: use SQL to summarize the business.

Why: companies store data in databases. If you want a data analyst job, you need to be comfortable asking databases questions.

Example question:

> Which product categories make the most money?

SQL version:

```sql
SELECT category, SUM(revenue)
FROM orders
GROUP BY category
ORDER BY revenue DESC;
```

That means:

> Group the orders by category, add up the money, and show the biggest categories first.

## Step 4: Load SQL Results Into pandas

Goal: use Python to clean and analyze the data.

Why: SQL is great for pulling and summarizing data. Python is great for cleaning, calculating new columns, and making charts.

SQL gets the ingredients.
Python cooks the meal.

## Step 5: Clean the Data

Goal: fix fields so they are useful.

Common cleaning tasks:

- convert text dates into real dates
- remove canceled orders from revenue analysis
- handle missing review scores
- calculate delivery days
- calculate whether an order was late

Why: raw data is rarely ready for analysis. A hiring manager wants to see that you can prepare data, not only make charts.

## Step 6: Build Charts

Goal: turn numbers into a story.

Charts in this project:

- monthly revenue trend
- top product categories by revenue
- revenue by customer state
- review score comparison for late vs on-time deliveries

Why: charts help managers understand the answer quickly.

## Step 7: Write Findings

Goal: explain what the business should learn from the data.

Bad finding:

> I made a bar chart.

Good finding:

> The top 5 product categories contributed 42% of delivered revenue, meaning revenue is concentrated in a small number of categories.

Hiring managers remember business thinking, not just tools.

