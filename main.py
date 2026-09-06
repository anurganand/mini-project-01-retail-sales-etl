from config import DATA_FILE_PATH

from src.extract import extract_data
from src.transform import (
    convert_order_date,
    standardize_text_columns,
    remove_empty_rows,
)
from src.validate import (
    check_missing_values,
    check_duplicate_orders,
    check_invalid_quantity,
    check_invalid_price,
)
from src.logger import logger
from src.load import load_data


def main():

    try:
        logger.info("=" * 50)
        logger.info("ETL Pipeline Started")

        # ==========================
        # Extract
        # ==========================
        logger.info("Starting data extraction...")

        df = extract_data(DATA_FILE_PATH)

        logger.info(
            f"Data extracted successfully. Total Records: {len(df)}"
        )

        # ==========================
        # Transform
        # ==========================
        logger.info("Starting data transformation...")

        df = convert_order_date(df)
        logger.info("Converted order_date to datetime.")

        df = standardize_text_columns(df)
        logger.info("Standardized text columns.")

        df = remove_empty_rows(df)
        logger.info("Removed completely empty rows.")

        logger.info("Data transformation completed.")

        # ==========================
        # Validate
        # ==========================
        logger.info("Starting data validation...")

        missing_values = check_missing_values(df)
        duplicate_orders = check_duplicate_orders(df)
        invalid_quantity = check_invalid_quantity(df)
        invalid_price = check_invalid_price(df)

        logger.info("Data validation completed.")

        # ==========================
        # Load
        # ==========================
        logger.info("Loading data into PostgreSQL...")

        loaded_records = load_data(df)

        logger.info(
            f"Data loading completed. Records loaded: {loaded_records}"
        )

        # ==========================
        # Validation Report
        # ==========================
        print("\n" + "=" * 50)
        print("VALIDATION REPORT")
        print("=" * 50)

        print("\n1. Missing Values Report")
        print(missing_values)

        print("\n2. Duplicate Orders Report")
        print(duplicate_orders)

        print("\n3. Invalid Quantity Report")
        print(invalid_quantity)

        print("\n4. Invalid Price Report")
        print(invalid_price)

        # ==========================
        # Dataset Summary
        # ==========================
        print("\n" + "=" * 50)
        print("RETAIL SALES DATASET REPORT")
        print("=" * 50)

        print("\n1. First 5 Rows")
        print(df.head())

        print("\n2. Last 5 Rows")
        print(df.tail())

        print("\n3. Dataset Shape")
        print(df.shape)

        print("\n4. Column Names")
        print(df.columns)

        print("\n5. Dataset Information")
        df.info()

        logger.info("ETL Pipeline Completed Successfully.")
        logger.info("=" * 50)

    except Exception as e:

        logger.exception("ETL Pipeline Failed")

        print("\n" + "=" * 50)
        print("ETL FAILED")
        print("=" * 50)
        print(f"Error: {e}")


if __name__ == "__main__":
    main()