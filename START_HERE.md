# Start Here

This is the beginner path. Follow it in order.

## Step 1: Understand the Goal

You are building a small analyst project that proves this:

> I can take real business data, use SQL to explore it, clean it with Python, and explain useful findings.

That is the same workflow many entry-level data analysts do at work.

## Step 2: Download the Data

Download the dataset from Kaggle:

https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Put the CSV files inside:

```text
data/raw/
```

Why we do this:

Raw data is your source of truth. We keep it separate so we do not accidentally damage it.

## Step 3: Check the Data Files

Run:

```bash
python src/00_check_data.py
```

Goal:

Make sure all expected files are present before doing any analysis.

Why:

If one file is missing, later code will fail. This step catches the problem early.

## Step 4: Build the Database

Run:

```bash
python src/01_build_database.py
```

Goal:

Convert CSV files into database tables.

Why:

CSV files are like separate sheets of paper. A database lets us connect them using IDs like `order_id`, `customer_id`, and `product_id`.

## Step 5: Run SQL Exploration

Run:

```bash
python src/02_sql_exploration.py
```

Goal:

Use SQL to answer business questions.

Why:

Most company data lives in databases. SQL is how analysts ask those databases questions.

## Step 6: Clean and Visualize With Python

Run:

```bash
python src/03_clean_analyze_visualize.py
```

Goal:

Create a cleaned analysis dataset, charts, and summary numbers.

Why:

Python is useful after SQL because it can clean dates, calculate new columns, and create visuals.

## Step 7: Update the README Findings

Open:

```text
outputs/analysis_summary.md
```

Copy the important numbers into the `Key Findings` section of `README.md`.

Why:

Your portfolio should not only show code. It should show what the business learned from the data.

## What to Explain in an Interview

Use this simple explanation:

> I used the Olist e-commerce dataset to analyze delivered orders, revenue, customer geography, product categories, delivery lateness, and review scores. I loaded the raw CSV files into SQLite, used SQL joins and aggregations to answer business questions, then used pandas to clean dates and calculate revenue, delivery days, and late-delivery flags. Finally, I created charts and summarized the business findings in the README.

