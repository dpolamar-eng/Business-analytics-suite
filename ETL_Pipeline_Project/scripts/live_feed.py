import sqlite3
import pandas as pd
import random
import time
from datetime import datetime
import os

# Live Data Simulator for Project 1
# This simulates an active 'Ecommerce Store' sending real-time sales data.

DB_PATH = 'data/analytics.db'

def simulate_real_time_sales():
    if not os.path.exists(DB_PATH):
        print("Error: Database not found. Run main.py first.")
        return

    print("==========================================")
    print("      LIVE ECOMMERCE SALES SIMULATOR      ")
    print("==========================================\n")
    print("Pushing real-time orders to analytics.db every 3 seconds...")
    print("Press Ctrl+C to stop.\n")

    conn = sqlite3.connect(DB_PATH)
    
    # Get available products to assign to random orders
    products_df = pd.read_sql("SELECT product_id FROM dim_products", conn)
    product_list = products_df['product_id'].tolist()
    
    # Get available customers
    customers_df = pd.read_sql("SELECT customer_id FROM dim_customers", conn)
    customer_list = customers_df['customer_id'].tolist()

    try:
        while True:
            # Simulate a new order
            new_order = {
                'order_id': random.randint(10000, 99999),
                'customer_id': random.choice(customer_list),
                'product_id': random.choice(product_list),
                'quantity': random.randint(1, 5),
                'order_date': datetime.now().strftime('%Y-%m-%d')
            }
            
            # Fetch product price for revenue calculation
            price_res = conn.execute(f"SELECT price FROM dim_products WHERE product_id = {new_order['product_id']}").fetchone()
            price = price_res[0] if price_res else 50.0
            revenue = new_order['quantity'] * price
            
            # Insert into fact_sales
            query = f"""
            INSERT INTO fact_sales (order_id, customer_id, product_id, quantity, order_date, revenue)
            VALUES ({new_order['order_id']}, {new_order['customer_id']}, {new_order['product_id']}, 
                    {new_order['quantity']}, '{new_order['order_date']}', {revenue})
            """
            conn.execute(query)
            conn.commit()
            
            print(f"[{datetime.now().strftime('%H:%M:%S')}] New Order: ID {new_order['order_id']} | Rev: ${revenue:,.2f} | Customer: {new_order['customer_id']}")
            
            time.sleep(3)

    except KeyboardInterrupt:
        print("\nSimulator stopped.")
    finally:
        conn.close()

if __name__ == "__main__":
    simulate_real_time_sales()
