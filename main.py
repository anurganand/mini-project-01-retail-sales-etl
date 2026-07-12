from src.extract import extract_data
from src.validate import check_missing_values


def main():
    file_path = "data/raw/retail_sales.csv"

    df = extract_data(file_path)
    missing_values = check_missing_values(df)
    
    print("\nMissing Values Report")
    print(missing_values)


    print("=" * 50)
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
    print(df.info())


if __name__ == "__main__":
    main()