import os

from sqlalchemy import create_engine
from sqlalchemy.engine import URL


DB_USER = "postgres"
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = "localhost"
DB_PORT = 5432
DB_NAME = "retail_db"


DB_URL = URL.create(
    drivername="postgresql+psycopg",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME,
)

engine = create_engine(DB_URL)


def test_connection():
    with engine.connect() as connection:
        print("Database connection successful!")


if __name__ == "__main__":
    test_connection()