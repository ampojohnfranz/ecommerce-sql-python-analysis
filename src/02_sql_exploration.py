import sqlite3
from pathlib import Path

import pandas as pd


DB_PATH = Path("data/olist_ecommerce.db")
OUTPUT_DIR = Path("outputs/query_results")


QUERIES = {
    "top_categories_by_revenue": """
        SELECT
            COALESCE(t.product_category_name_english, p.product_category_name, 'unknown') AS product_category,
            COUNT(DISTINCT o.order_id) AS orders,
            ROUND(SUM(oi.price + oi.freight_value), 2) AS total_revenue
        FROM orders o
        JOIN order_items oi
            ON o.order_id = oi.order_id
        LEFT JOIN products p
            ON oi.product_id = p.product_id
        LEFT JOIN product_category_translation t
            ON p.product_category_name = t.product_category_name
        WHERE o.order_status = 'delivered'
        GROUP BY product_category
        ORDER BY total_revenue DESC
        LIMIT 10;
    """,
    "revenue_by_state": """
        SELECT
            c.customer_state,
            COUNT(DISTINCT o.order_id) AS orders,
            ROUND(SUM(oi.price + oi.freight_value), 2) AS total_revenue
        FROM orders o
        JOIN customers c
            ON o.customer_id = c.customer_id
        JOIN order_items oi
            ON o.order_id = oi.order_id
        WHERE o.order_status = 'delivered'
        GROUP BY c.customer_state
        ORDER BY total_revenue DESC;
    """,
    "monthly_revenue": """
        SELECT
            SUBSTR(o.order_purchase_timestamp, 1, 7) AS order_month,
            COUNT(DISTINCT o.order_id) AS orders,
            ROUND(SUM(oi.price + oi.freight_value), 2) AS total_revenue
        FROM orders o
        JOIN order_items oi
            ON o.order_id = oi.order_id
        WHERE o.order_status = 'delivered'
        GROUP BY order_month
        ORDER BY order_month;
    """,
    "review_score_by_delivery_status": """
        SELECT
            CASE
                WHEN DATE(o.order_delivered_customer_date) > DATE(o.order_estimated_delivery_date)
                THEN 'Late'
                ELSE 'On Time or Early'
            END AS delivery_status,
            COUNT(DISTINCT o.order_id) AS reviewed_orders,
            ROUND(AVG(r.review_score), 2) AS average_review_score
        FROM orders o
        JOIN order_reviews r
            ON o.order_id = r.order_id
        WHERE o.order_status = 'delivered'
          AND o.order_delivered_customer_date IS NOT NULL
          AND o.order_estimated_delivery_date IS NOT NULL
        GROUP BY delivery_status;
    """,
}


def main() -> None:
    if not DB_PATH.exists():
        raise FileNotFoundError("Database not found. Run src/01_build_database.py first.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        for name, query in QUERIES.items():
            df = pd.read_sql_query(query, conn)
            output_path = OUTPUT_DIR / f"{name}.csv"
            df.to_csv(output_path, index=False)
            print(f"Saved {output_path}")
            print(df.head(), "\n")


if __name__ == "__main__":
    main()

