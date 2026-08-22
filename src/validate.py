import pandas as pd


EXPECTED_COLUMNS = {
    "customers": [
        "customer_id",
        "customer_unique_id",
        "customer_zip_code_prefix",
        "customer_city",
        "customer_state"
    ],

    "orders": [
        "order_id",
        "customer_id",
        "order_status",
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ],

    "order_items": [
        "order_id",
        "order_item_id",
        "product_id",
        "seller_id",
        "shipping_limit_date",
        "price",
        "freight_value"
    ],

    "payments": [
        "order_id",
        "payment_sequential",
        "payment_type",
        "payment_installments",
        "payment_value"
    ],

    "products": [
        "product_id",
        "product_category_name",
        "product_name_lenght",
        "product_description_lenght",
        "product_photos_qty",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ]
}


FILE_PATHS = {
    "customers": "Data/raw/olist_customers_dataset.csv",
    "orders": "Data/raw/olist_orders_dataset.csv",
    "order_items": "Data/raw/olist_order_items_dataset.csv",
    "payments": "Data/raw/olist_order_payments_dataset.csv",
    "products": "Data/raw/olist_products_dataset.csv"
}


def validate_columns(data, expected_columns):
    missing = set(expected_columns) - set(data.columns)

    if missing:
        return False, missing

    return True, None


def validate_missing_values(data):
    missing_values = data.isnull().sum()
    total_missing = missing_values.sum()

    if total_missing > 0:
        return False, missing_values[missing_values > 0]

    return True, None


def validate_duplicates(data):
    duplicate_count = data.duplicated().sum()

    if duplicate_count > 0:
        return False, duplicate_count

    return True, 0


def validate_dataset(name):

    print(f"\nChecking {name}...")

    data = pd.read_csv(FILE_PATHS[name])

    # Schema validation
    schema_valid, missing_columns = validate_columns(
        data,
        EXPECTED_COLUMNS[name]
    )

    if schema_valid:
        print("✅ Schema valid")
    else:
        print("❌ Schema invalid")
        print("Missing columns:", missing_columns)

    # Missing values
    missing_valid, missing_values = validate_missing_values(data)

    if missing_valid:
        print("✅ No missing values")
    else:
        print("⚠️ Missing values found")
        print(missing_values)

    # Duplicate rows
    duplicate_valid, duplicate_count = validate_duplicates(data)

    if duplicate_valid:
        print("✅ No duplicate rows")
    else:
        print(f"⚠️ Duplicate rows found: {duplicate_count}")

    return data


if __name__ == "__main__":

    print("===================================")
    print("   RETAILFLOW DATA VALIDATION")
    print("===================================")

    datasets = {}

    for name in FILE_PATHS:
        datasets[name] = validate_dataset(name)

    print("\n===================================")
    print("   VALIDATION COMPLETE")
    print("===================================")