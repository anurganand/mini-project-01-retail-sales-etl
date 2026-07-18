from src.extract import extract_data
from src.transform import (
    convert_order_date,
    standardize_text_columns,
)
from src.validate import (
    check_missing_values,
    check_duplicate_orders,
    check_invalid_quantity,
    check_invalid_price,
)


def main():
    file_path = "data/raw/retail_sales.csv"

    # ==========================
    # Extract
    # ==========================
    df = extract_data(file_path)

    # ==========================
    # Transform
    # ==========================
    df = convert_order_date(df)
    df = standardize_text_columns(df)

    # ==========================
    # Validate
    # ==========================
    missing_values = check_missing_values(df)
    duplicate_orders = check_duplicate_orders(df)
    invalid_quantity = check_invalid_quantity(df)
    invalid_price = check_invalid_price(df)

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


if __name__ == "__main__":
    main()