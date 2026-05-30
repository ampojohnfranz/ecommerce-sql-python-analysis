from pathlib import Path


RAW_DIR = Path("data/raw")

EXPECTED_FILES = [
    "olist_customers_dataset.csv",
    "olist_geolocation_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset.csv",
    "olist_orders_dataset.csv",
    "olist_products_dataset.csv",
    "olist_sellers_dataset.csv",
    "product_category_name_translation.csv",
]


def main() -> None:
    missing_files = [file_name for file_name in EXPECTED_FILES if not (RAW_DIR / file_name).exists()]

    if missing_files:
        print("Missing dataset files:")
        for file_name in missing_files:
            print(f"- {file_name}")
        print("\nDownload them from Kaggle and place them in data/raw/.")
        raise SystemExit(1)

    print("All expected dataset files are present.")


if __name__ == "__main__":
    main()

