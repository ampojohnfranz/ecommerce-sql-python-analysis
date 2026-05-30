import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


DB_PATH = Path("data/olist_ecommerce.db")
PROCESSED_DIR = Path("data/processed")
CHART_DIR = Path("outputs/charts")


ANALYSIS_QUERY = """
    SELECT
        o.order_id,
        o.order_status,
        o.order_purchase_timestamp,
        o.order_delivered_customer_date,
        o.order_estimated_delivery_date,
        c.customer_state,
        COALESCE(t.product_category_name_english, p.product_category_name, 'unknown') AS product_category,
        oi.price,
        oi.freight_value,
        r.review_score
    FROM orders o
    JOIN customers c
        ON o.customer_id = c.customer_id
    JOIN order_items oi
        ON o.order_id = oi.order_id
    LEFT JOIN products p
        ON oi.product_id = p.product_id
    LEFT JOIN product_category_translation t
        ON p.product_category_name = t.product_category_name
    LEFT JOIN order_reviews r
        ON o.order_id = r.order_id
    WHERE o.order_status = 'delivered';
"""


def load_analysis_data() -> pd.DataFrame:
    if not DB_PATH.exists():
        raise FileNotFoundError("Database not found. Run src/01_build_database.py first.")

    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(ANALYSIS_QUERY, conn)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    date_columns = [
        "order_purchase_timestamp",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ]
    for column in date_columns:
        df[column] = pd.to_datetime(df[column], errors="coerce")

    df["revenue"] = df["price"].fillna(0) + df["freight_value"].fillna(0)
    df["order_month"] = df["order_purchase_timestamp"].dt.to_period("M").astype(str)
    df["delivery_days"] = (
        df["order_delivered_customer_date"] - df["order_purchase_timestamp"]
    ).dt.days
    df["is_late"] = df["order_delivered_customer_date"] > df["order_estimated_delivery_date"]
    df["product_category"] = df["product_category"].fillna("unknown")

    return df


def save_chart(path: Path) -> None:
    plt.tight_layout()
    plt.savefig(path, dpi=160, bbox_inches="tight")
    plt.close()
    print(f"Saved {path}")


def chart_monthly_revenue(df: pd.DataFrame) -> None:
    monthly = df.groupby("order_month", as_index=False)["revenue"].sum()

    plt.figure(figsize=(12, 6))
    plt.plot(monthly["order_month"], monthly["revenue"], marker="o")
    plt.title("Monthly Delivered Revenue")
    plt.xlabel("Order Month")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)
    plt.grid(axis="y", alpha=0.3)
    save_chart(CHART_DIR / "monthly_revenue.png")


def chart_top_categories(df: pd.DataFrame) -> None:
    top_categories = (
        df.groupby("product_category", as_index=False)["revenue"]
        .sum()
        .sort_values("revenue", ascending=False)
        .head(10)
    )

    plt.figure(figsize=(12, 6))
    plt.barh(top_categories["product_category"], top_categories["revenue"])
    plt.gca().invert_yaxis()
    plt.title("Top 10 Product Categories by Delivered Revenue")
    plt.xlabel("Revenue")
    plt.ylabel("Product Category")
    plt.grid(axis="x", alpha=0.3)
    save_chart(CHART_DIR / "top_categories_by_revenue.png")


def chart_revenue_by_state(df: pd.DataFrame) -> None:
    state_revenue = (
        df.groupby("customer_state", as_index=False)["revenue"]
        .sum()
        .sort_values("revenue", ascending=False)
        .head(10)
    )

    plt.figure(figsize=(10, 6))
    plt.bar(state_revenue["customer_state"], state_revenue["revenue"])
    plt.title("Top 10 Customer States by Delivered Revenue")
    plt.xlabel("Customer State")
    plt.ylabel("Revenue")
    plt.grid(axis="y", alpha=0.3)
    save_chart(CHART_DIR / "revenue_by_state.png")


def chart_review_by_delivery_status(df: pd.DataFrame) -> None:
    review_df = df.dropna(subset=["review_score"]).copy()
    review_df["delivery_status"] = review_df["is_late"].map(
        {True: "Late", False: "On Time or Early"}
    )

    plt.figure(figsize=(8, 6))
    avg_scores = review_df.groupby("delivery_status", as_index=False)["review_score"].mean()
    plt.bar(avg_scores["delivery_status"], avg_scores["review_score"])
    plt.title("Average Review Score by Delivery Status")
    plt.xlabel("Delivery Status")
    plt.ylabel("Average Review Score")
    plt.ylim(0, 5)
    plt.grid(axis="y", alpha=0.3)
    save_chart(CHART_DIR / "review_score_by_delivery_status.png")


def write_summary(df: pd.DataFrame) -> None:
    summary_path = Path("outputs/analysis_summary.md")

    total_revenue = df["revenue"].sum()
    total_orders = df["order_id"].nunique()
    avg_review_score = df["review_score"].mean()
    avg_delivery_days = df["delivery_days"].mean()
    late_rate = df["is_late"].mean()

    top_category = (
        df.groupby("product_category")["revenue"].sum().sort_values(ascending=False).index[0]
    )
    top_state = df.groupby("customer_state")["revenue"].sum().sort_values(ascending=False).index[0]

    content = f"""# Analysis Summary

- Total delivered revenue analyzed: R$ {total_revenue:,.2f}
- Total delivered orders analyzed: {total_orders:,}
- Average review score: {avg_review_score:.2f}
- Average delivery time: {avg_delivery_days:.1f} days
- Late delivery rate: {late_rate:.1%}
- Top revenue category: {top_category}
- Top revenue customer state: {top_state}

Use these numbers to update the Key Findings section in README.md.
"""

    summary_path.write_text(content, encoding="utf-8")
    print(f"Saved {summary_path}")


def main() -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    CHART_DIR.mkdir(parents=True, exist_ok=True)

    raw_df = load_analysis_data()
    clean_df = clean_data(raw_df)

    clean_output_path = PROCESSED_DIR / "olist_analysis_clean.csv"
    clean_df.to_csv(clean_output_path, index=False)
    print(f"Saved {clean_output_path}")

    chart_monthly_revenue(clean_df)
    chart_top_categories(clean_df)
    chart_revenue_by_state(clean_df)
    chart_review_by_delivery_status(clean_df)
    write_summary(clean_df)


if __name__ == "__main__":
    main()
