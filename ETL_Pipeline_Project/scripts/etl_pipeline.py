import pandas as pd
import sqlite3
import os

def run_etl():
    """Main ETL workflow: Extract from CSV, Transform with Pandas, Load to SQLite."""
    print("Initializing ETL Pipeline...")

    # Define paths
    raw_path = 'data/raw'
    db_path = 'data/analytics.db'

    # --- 1. EXTRACTION ---
    print("Step 1: Ingesting raw CSV files...")
    df_customers = pd.read_csv(f'{raw_path}/customers.csv')
    df_products = pd.read_csv(f'{raw_path}/products.csv')
    df_orders = pd.read_csv(f'{raw_path}/orders.csv')

    # --- 2. TRANSFORMATION ---
    print("Step 2: Cleaning and transforming data...")

    # Data Cleaning: Customers
    df_customers = df_customers.drop_duplicates(subset=['customer_id'])
    df_customers['email'] = df_customers['email'].fillna('N/A')

    # Data Cleaning: Orders
    df_orders['order_date'] = pd.to_datetime(df_orders['order_date'], errors='coerce')
    df_orders = df_orders.dropna(subset=['order_date'])
    df_orders = df_orders[df_orders['quantity'] > 0] # Filter invalid quantities

    # Feature Engineering: Join and calculate Total Price
    df_fact = df_orders.merge(df_products, on='product_id', how='inner')
    df_fact['revenue'] = df_fact['quantity'] * df_fact['price']

    # --- 3. LOADING ---
    print(f"Step 3: Loading into SQLite database at {db_path}...")
    conn = sqlite3.connect(db_path)
    
    # Write to SQL
    df_customers.to_sql('dim_customers', conn, if_exists='replace', index=False)
    df_products.to_sql('dim_products', conn, if_exists='replace', index=False)
    df_fact.to_sql('fact_sales', conn, if_exists='replace', index=False)

    # Verification Query
    row_count = pd.read_sql("SELECT COUNT(*) FROM fact_sales", conn).iloc[0,0]
    print(f"ETL Complete. {row_count} sales records loaded.")
    
    conn.close()

if __name__ == "__main__":
    run_etl()
