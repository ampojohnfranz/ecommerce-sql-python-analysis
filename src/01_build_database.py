import sqlite3
from pathlib import Path

import pandas as pd


RAW_DIR = Path("data/raw")
DB_PATH = Path("data/olist_ecommerce.db")

CSV_TO_TABLE = {
    "olist_customers_dataset.csv": "customers",
    "olist_geolocation_dataset.csv": "geolocation",
    "olist_order_items_dataset.csv": "order_items",
    "olist_order_payments_dataset.csv": "order_payments",
    "olist_order_reviews_dataset.csv": "order_reviews",
    "olist_orders_dataset.csv": "orders",
    "olist_products_dataset.csv": "products",
    "olist_sellers_dataset.csv": "sellers",
    "product_category_name_translation.csv": "product_category_translation",
}


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
        .str.replace("-", "_", regex=False)
    )
    return df


def main() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        for csv_name, table_name in CSV_TO_TABLE.items():
            csv_path = RAW_DIR / csv_name
            if not csv_path.exists():
                raise FileNotFoundError(f"Missing file: {csv_path}")

            print(f"Loading {csv_name} into table '{table_name}'...")
            df = pd.read_csv(csv_path)
            df = clean_column_names(df)
            df.to_sql(table_name, conn, if_exists="replace", index=False)

    print(f"\nDatabase created: {DB_PATH}")


if __name__ == "__main__":
    main()

