import pandas as pd
import os


# -----------------------------
# FOLDER SETUP
# -----------------------------

RAW_PATH = "Data/raw"
PROCESSED_PATH = "Data/processed"

os.makedirs(PROCESSED_PATH, exist_ok=True)


# -----------------------------
# LOAD DATA
# -----------------------------

datasets = {
    "customers": "olist_customers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "products": "olist_products_dataset.csv"
}


loaded_data = {}

for name, file_name in datasets.items():

    file_path = os.path.join(RAW_PATH, file_name)

    print(f"\nLoading {name}...")

    data = pd.read_csv(file_path)

    loaded_data[name] = data

    print(f"Rows: {len(data)}")
    print(f"Columns: {len(data.columns)}")


# -----------------------------
# TRANSFORM CUSTOMERS
# -----------------------------

customers = loaded_data["customers"].copy()

customers = customers.drop_duplicates()

customers["customer_city"] = customers["customer_city"].fillna("unknown")
customers["customer_state"] = customers["customer_state"].fillna("unknown")

customers.to_csv(
    f"{PROCESSED_PATH}/customers_clean.csv",
    index=False
)

print("Customers transformed")


# -----------------------------
# TRANSFORM ORDERS
# -----------------------------

orders = loaded_data["orders"].copy()

orders = orders.drop_duplicates()

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    orders[column] = pd.to_datetime(
        orders[column],
        errors="coerce"
    )

orders.to_csv(
    f"{PROCESSED_PATH}/orders_clean.csv",
    index=False
)

print("Orders transformed")


# -----------------------------
# TRANSFORM ORDER ITEMS
# -----------------------------

order_items = loaded_data["order_items"].copy()

order_items = order_items.drop_duplicates()

order_items["price"] = pd.to_numeric(
    order_items["price"],
    errors="coerce"
)

order_items["freight_value"] = pd.to_numeric(
    order_items["freight_value"],
    errors="coerce"
)

order_items["price"] = order_items["price"].fillna(0)
order_items["freight_value"] = order_items["freight_value"].fillna(0)

order_items.to_csv(
    f"{PROCESSED_PATH}/order_items_clean.csv",
    index=False
)

print("Order items transformed")


# -----------------------------
# TRANSFORM PAYMENTS
# -----------------------------

payments = loaded_data["payments"].copy()

payments = payments.drop_duplicates()

payments["payment_value"] = pd.to_numeric(
    payments["payment_value"],
    errors="coerce"
)

payments["payment_value"] = payments["payment_value"].fillna(0)

payments.to_csv(
    f"{PROCESSED_PATH}/payments_clean.csv",
    index=False
)

print("Payments transformed")


# -----------------------------
# TRANSFORM PRODUCTS
# -----------------------------

products = loaded_data["products"].copy()

products = products.drop_duplicates()

products["product_category_name"] = (
    products["product_category_name"]
    .fillna("unknown")
)

numeric_columns = [
    "product_name_lenght",
    "product_description_lenght",
    "product_photos_qty",
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

for column in numeric_columns:

    products[column] = pd.to_numeric(
        products[column],
        errors="coerce"
    )

    products[column] = products[column].fillna(0)


products.to_csv(
    f"{PROCESSED_PATH}/products_clean.csv",
    index=False
)

print("Products transformed")


# -----------------------------
# COMPLETE
# -----------------------------

print("\n================================")
print("TRANSFORMATION COMPLETE")
print("================================")

print("\nProcessed files saved in:")
print("Data/processed/")