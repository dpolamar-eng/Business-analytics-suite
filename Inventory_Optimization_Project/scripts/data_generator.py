import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

def generate_inventory_data():
    np.random.seed(42)
    
    # 1. Product Catalog
    products = [
        {'product_id': 'P001', 'name': 'Classic White T-Shirt', 'category': 'Apparel', 'unit_cost': 15, 'lead_time_days': 5},
        {'product_id': 'P002', 'name': 'Premium Denim Jeans', 'category': 'Apparel', 'unit_cost': 45, 'lead_time_days': 10},
        {'product_id': 'P003', 'name': 'Bluetooth Headphones', 'category': 'Electronics', 'unit_cost': 80, 'lead_time_days': 15},
        {'product_id': 'P004', 'name': 'Smart Watch Series 5', 'category': 'Electronics', 'unit_cost': 150, 'lead_time_days': 12},
        {'product_id': 'P005', 'name': 'Organic Coffee Beans', 'category': 'Food', 'unit_cost': 12, 'lead_time_days': 3},
        {'product_id': 'P006', 'name': 'Stainless Steel Bottle', 'category': 'Home', 'unit_cost': 20, 'lead_time_days': 7},
        {'product_id': 'P007', 'name': 'Yoga Mat Pro', 'category': 'Fitness', 'unit_cost': 35, 'lead_time_days': 6},
        {'product_id': 'P008', 'name': 'Ergonomic Desk Chair', 'category': 'Home', 'unit_cost': 200, 'lead_time_days': 20},
    ]
    df_products = pd.DataFrame(products)
    
    # 2. Daily Sales Data (365 days)
    start_date = datetime(2023, 1, 1)
    dates = [start_date + timedelta(days=x) for x in range(365)]
    
    sales_records = []
    for date in dates:
        for p in products:
            # Random daily demand - some days 0, some days more
            # Adding some seasonality for Apparel/Electronics
            base_demand = np.random.randint(0, 10)
            if p['category'] == 'Apparel' and date.month in [11, 12]:
                base_demand += 5 # Winter/Holiday surge
            
            sales_records.append({
                'date': date,
                'product_id': p['product_id'],
                'units_sold': base_demand,
                'revenue': base_demand * (p['unit_cost'] * 1.5) # 50% markup
            })
            
    df_sales = pd.DataFrame(sales_records)
    
    # 3. Current Inventory Snapshot
    inventory_snapshot = []
    for p in products:
        inventory_snapshot.append({
            'product_id': p['product_id'],
            'current_stock': np.random.randint(10, 100),
            'last_restock_date': datetime(2023, 12, 25)
        })
    df_inventory = pd.DataFrame(inventory_snapshot)
    
    # Save to CSV
    os.makedirs('data', exist_ok=True)
    df_products.to_csv('data/products.csv', index=False)
    df_sales.to_csv('data/sales_history.csv', index=False)
    df_inventory.to_csv('data/current_inventory.csv', index=False)
    
    print("Supply Chain Data Generated Successfully!")

if __name__ == "__main__":
    generate_inventory_data()
