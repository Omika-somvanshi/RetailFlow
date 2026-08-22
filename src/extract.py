import pandas as pd
def extract_data(file_path):
    data = pd.read_csv(file_path)
    return data
datasets = {
    "customers": "Data/raw/olist_customers_dataset.csv",
    "orders": "Data/raw/olist_orders_dataset.csv",
    "order_items": "Data/raw/olist_order_items_dataset.csv",
    "payments": "Data/raw/olist_order_payments_dataset.csv",
    "products": "Data/raw/olist_products_dataset.csv"
}


loaded_data = {}
for name, path in datasets.items():
    data = extract_data(path)

    print(f"\n{name.upper()}")
    print(data.shape)

    loaded_data[name] = data
