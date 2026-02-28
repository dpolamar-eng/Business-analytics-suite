import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

# Time-Series Data Generator for Prediction Project
# This simulates 2 years of daily sales with seasonality and trends.

def generate_historical_sales(output_path='Sales_Prediction_Project/data/daily_sales.csv'):
    if not os.path.exists('Sales_Prediction_Project/data'):
        os.makedirs('Sales_Prediction_Project/data')
        
    print("Generating 2 years of historical sales data...")
    
    # 730 days of data (2 years)
    dates = [datetime(2022, 1, 1) + timedelta(days=i) for i in range(730)]
    
    # Base sales + Trend + Seasonality (Higher on weekends) + Random Noise
    base_sales = 500
    trend = np.linspace(0, 500, 730) # Growing trend over 2 years
    seasonality = [200 if d.weekday() >= 5 else 0 for d in dates] # Weekends spike
    noise = np.random.normal(0, 50, 730)
    
    daily_revenue = base_sales + trend + seasonality + noise
    
    df = pd.DataFrame({
        'date': dates,
        'revenue': daily_revenue
    })
    
    # Optional: Save with some missing dates for "Cleaning" practice if needed
    df.to_csv(output_path, index=False)
    print(f"Success: {len(df)} days of sales history saved to {output_path}.")

if __name__ == "__main__":
    generate_historical_sales()
