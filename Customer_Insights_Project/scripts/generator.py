import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

def generate_customer_behavior(output_path='data/transactions.csv'):
    """Generates customer transactions with realistic behavioral clusters."""
    if not os.path.exists('data'):
        os.makedirs('data')
        
    print("Generating behavioral transaction data...")
    
    # Define Customer Archetypes
    # 1. Loyalists: Buy often, high value, recently active
    # 2. At Risk: Used to buy often, but went quiet 6 months ago
    # 3. Newbies: Recently joined, 1-2 transactions
    # 4. Big Ticket: Low frequency, but very high monetary value
    
    archetypes = [
        {'name': 'Loyalist', 'count': 50, 'freq_range': (10, 25), 'monetary_range': (50, 150), 'recency_days': (1, 30)},
        {'name': 'At Risk', 'count': 40, 'freq_range': (8, 15), 'monetary_range': (40, 100), 'recency_days': (180, 250)},
        {'name': 'Newbie', 'count': 80, 'freq_range': (1, 3), 'monetary_range': (20, 80), 'recency_days': (1, 15)},
        {'name': 'Big Ticket', 'count': 20, 'freq_range': (1, 3), 'monetary_range': (500, 1500), 'recency_days': (10, 100)},
        {'name': 'Hibernating', 'count': 60, 'freq_range': (1, 2), 'monetary_range': (10, 50), 'recency_days': (300, 450)},
    ]
    
    transactions = []
    base_date = datetime(2025, 2, 28) # Today
    
    customer_id = 1000
    for arch in archetypes:
        for _ in range(arch['count']):
            customer_id += 1
            num_orders = random.randint(*arch['freq_range'])
            
            # Generate orders for this customer
            for i in range(num_orders):
                # Calculate the date based on recency + spread
                if i == 0: # Last order (Defines Recency)
                    order_date = base_date - timedelta(days=random.randint(*arch['recency_days']))
                else: # Past orders
                    order_date = last_date - timedelta(days=random.randint(20, 60))
                
                last_date = order_date
                
                transactions.append({
                    'customer_id': customer_id,
                    'order_id': f'ORD-{random.randint(10000, 99999)}',
                    'order_date': order_date.strftime('%Y-%m-%d'),
                    'order_amount': round(random.uniform(*arch['monetary_range']), 2),
                    'payment_method': random.choice(['Credit Card', 'PayPal', 'GPay', 'Stripe'])
                })

    df = pd.DataFrame(transactions)
    df.to_csv(output_path, index=False)
    print(f"Success: 250 customers and {len(df)} transactions generated at {output_path}.")

if __name__ == "__main__":
    generate_customer_behavior()
