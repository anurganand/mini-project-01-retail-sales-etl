import pandas as pd

from src.database import engine
from src.logger import logger


def load_data(df):

    existing_orders = pd.read_sql(
        "SELECT order_id FROM retail_sales",
        engine
    )

    existing_order_ids = existing_orders["order_id"].tolist()

    df_new = df[~df["order_id"].isin(existing_order_ids)]

    if df_new.empty:
        logger.info("No new records to load.")
        return 0

    df_new.to_sql(
        "retail_sales",
        engine,
        if_exists="append",
        index=False
    )

    logger.info(
        f"Records loaded into PostgreSQL: {len(df_new)}"
    )

    return len(df_new)