def check_missing_values(df):
    missing_values = df.isnull().sum()
    return missing_values


def check_duplicate_orders(df):
    duplicate_rows = df.duplicated(subset=["order_id"])
    duplicate_orders = df[duplicate_rows]
    return duplicate_orders


def check_invalid_quantity(df):
    invalid_quantity = df[df["quantity"] <= 0]
    return invalid_quantity


def check_invalid_price(df):
    invalid_price = df[df["price"] <= 0]
    return invalid_price