import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

def generate_raw_data(output_dir='data/raw'):
    """Generates synthetic dirty data for ETL practice."""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    print(f"Generating raw data in {output_dir}...")

    # 1. Customers Data
    customers = {
        'customer_id': range(101, 131),
        'name': [f"Customer_{i}" for i in range(30)],
        'email': [f"user_{i}@example.com" if i % 7 != 0 else np.nan for i in range(30)],
        'signup_date': [(datetime(2023, 1, 1) + timedelta(days=random.randint(0, 365))).strftime('%Y-%m-%d') for _ in range(30)]
    }
    df_customers = pd.DataFrame(customers)
    # Add duplicates
    df_customers = pd.concat([df_customers, df_customers.iloc[[0, 1]]], ignore_index=True)
    df_customers.to_csv(f"{output_dir}/customers.csv", index=False)

    # 2. Products Data
    products = [
        {'product_id': 1, 'product_name': 'MacBook Pro', 'category': 'Electronics', 'price': 1999},
        {'product_id': 2, 'product_name': 'iPhone 15', 'category': 'Electronics', 'price': 999},
        {'product_id': 3, 'product_name': 'Dell Monitor', 'category': 'Electronics', 'price': 450},
        {'product_id': 4, 'product_name': 'Ergonomic Desk', 'category': 'Furniture', 'price': 300},
        {'product_id': 5, 'product_name': 'Smart Watch', 'category': 'Electronics', 'price': 250},
        {'product_id': 6, 'product_name': 'Office Chair', 'category': 'Furniture', 'price': 180},
    ]
    pd.DataFrame(products).to_csv(f"{output_dir}/products.csv", index=False)

    # 3. Orders Data
    orders = []
    for i in range(1, 251):
        order_date = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 90))
        orders.append({
            'order_id': 5000 + i,
            'customer_id': random.randint(101, 135), # Some invalid IDs for JOIN testing
            'product_id': random.randint(1, 6),
            'quantity': random.choice([1, 2, 3, -1, 5]), # Include some negative quantities to clean
            'order_date': order_date.strftime('%Y-%m-%d') if i % 15 != 0 else 'null'
        })
    pd.DataFrame(orders).to_csv(f"{output_dir}/orders.csv", index=False)

    print("Data generation complete.")

if __name__ == "__main__":
    generate_raw_data()
