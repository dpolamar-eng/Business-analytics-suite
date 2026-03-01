import pandas as pd
import os
import sys

def validate_data():
    print("SEARCH: Starting Data Quality Validation Check...")
    
    files = {
        'products': 'data/products.csv',
        'sales': 'data/sales_history.csv',
        'inventory': 'data/current_inventory.csv'
    }
    
    is_valid = True
    
    for name, path in files.items():
        if not os.path.exists(path):
            print(f"ERROR: {path} is missing!")
            is_valid = False
            continue
            
        df = pd.read_csv(path)
        
        # 1. Null Check
        if df.isnull().values.any():
            print(f"WARNING: {name} data contains missing values.")
            is_valid = False
            
        # 2. Schema Check (Specific examples)
        if name == 'products' and 'unit_cost' in df.columns:
            if (df['unit_cost'] <= 0).any():
                print(f"CRITICAL: Negative/Zero cost found in {name}!")
                is_valid = False
        
        if name == 'sales' and 'units_sold' in df.columns:
            if (df['units_sold'] < 0).any():
                print(f"CRITICAL: Negative sales detected in {name}!")
                is_valid = False

    if is_valid:
        print("SUCCESS: Data Quality Passed: No missing values or negative logic errors found.")
    else:
        print("STOP: Data Quality Failed: Please check the logs above.")
        
    return is_valid

if __name__ == "__main__":
    validate_data()
