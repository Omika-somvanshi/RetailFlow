import pandas as pd
import os
from sqlalchemy import create_engine, text


# -----------------------------
# DATABASE CONFIGURATION
# -----------------------------

DB_USER = "retailflow"
DB_PASSWORD = "retailflow123"
DB_HOST = "retailflow-postgres"
DB_PORT = "5432"
DB_NAME = "retailflow"


# -----------------------------
# PROCESSED DATA PATH
# -----------------------------

PROCESSED_PATH = "/opt/airflow/Data/processed"


# -----------------------------
# CONNECT TO POSTGRESQL
# -----------------------------

DATABASE_URL = (
    f"postgresql+psycopg2://"
    f"{DB_USER}:{DB_PASSWORD}@"
    f"{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL)

print("Connected to PostgreSQL database")


# -----------------------------
# FILES TO LOAD
# -----------------------------

datasets = {
    "customers": "customers_clean.csv",
    "orders": "orders_clean.csv",
    "order_items": "order_items_clean.csv",
    "payments": "payments_clean.csv",
    "products": "products_clean.csv"
}


# -----------------------------
# CLEAR EXISTING DATA
# WITHOUT DROPPING TABLES
# -----------------------------

with engine.begin() as connection:

    # Child tables first
    for table_name in [
        "order_items",
        "payments",
        "orders",
        "customers",
        "products"
    ]:

        connection.execute(
            text(f"DELETE FROM {table_name}")
        )

print("Existing data cleared")


# -----------------------------
# LOAD DATA INTO POSTGRESQL
# -----------------------------

for table_name, file_name in datasets.items():

    file_path = os.path.join(PROCESSED_PATH, file_name)

    print(f"\nLoading {table_name}...")

    data = pd.read_csv(file_path)

    data.to_sql(
        table_name,
        engine,
        if_exists="append",
        index=False
    )

    print(f"Loaded {len(data)} rows into {table_name}")


# -----------------------------
# VERIFY TABLES
# -----------------------------

with engine.connect() as connection:

    result = connection.execute(
        text("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
            ORDER BY table_name
        """)
    )

    tables = result.fetchall()

print("\nTables in database:")

for table in tables:
    print(f"✓ {table[0]}")