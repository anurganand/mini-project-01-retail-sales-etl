import pandas as pd


def convert_order_date(df):
    """
    Convert order_date column from string to datetime.
    """
    df["order_date"] = pd.to_datetime(
        df["order_date"],
        format="%d-%m-%Y"
    )
    return df

def remove_empty_rows(df):
    """
    Remove rows where all columns are null.
    """
    df = df.dropna(how="all")
    return df

def standardize_text_columns(df):
    """
    Standardize text columns by removing extra spaces
    and converting values to Title Case.
    """

    text_columns = [
        "customer_name",
        "product",
        "category"
    ]

    for column in text_columns:
        df[column] = (
            df[column]
            .str.strip()
            .str.title()
        )

    return df