import pandas as pd
import numpy as np
import datetime as dt
import os

def perform_rfm_analysis(input_path='data/transactions.csv', output_path='data/processed_customers.csv'):
    """Performs RFM (Recency, Frequency, Monetary) Analysis for Customer Segmentation."""
    
    # 1. Load Data
    df = pd.read_csv(input_path)
    df['order_date'] = pd.to_datetime(df['order_date'])
    
    # Define current date for Recency calculation (Using the latest date in data + 1)
    snapshot_date = df['order_date'].max() + dt.timedelta(days=1)
    
    # 2. Calculate RFM Metrics
    # - Recency: Days since last order
    # - Frequency: Total orders for that customer
    # - Monetary: Total spend for that customer
    
    rfm = df.groupby('customer_id').agg({
        'order_date': lambda x: (snapshot_date - x.max()).days,
        'order_id': 'count',
        'order_amount': 'sum'
    })
    
    rfm.rename(columns={
        'order_date': 'Recency',
        'order_id': 'Frequency',
        'order_amount': 'Monetary'
    }, inplace=True)
    
    # 3. Assign RFM Scores (1-5 Scale)
    # Using Quantiles for ranking (Basic but strong statistical method)
    # 1 is worst, 5 is best
    
    # Recency: Lower is better (1 is oldest, 5 is newest)
    # Frequency: Higher is better
    # Monetary: Higher is better
    
    rfm['R_Score'] = pd.qcut(rfm['Recency'], 5, labels=[5, 4, 3, 2, 1])
    rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])
    rfm['M_Score'] = pd.qcut(rfm['Monetary'], 5, labels=[1, 2, 3, 4, 5])
    
    # 4. Final RFM Segment Logic
    # Concatenate scores to get a string (e.g., "555" for Champions)
    rfm['RFM_Concat'] = rfm.R_Score.astype(str) + rfm.F_Score.astype(str) + rfm.M_Score.astype(str)
    rfm['RFM_Total_Score'] = rfm[['R_Score', 'F_Score', 'M_Score']].sum(axis=1)
    
    # Define Human-Readable Segments (The "Strong Insight" part)
    # This logic matches a Data Analyst's role to translate numbers into business labels
    def segment_me(df):
        rs = int(df['R_Score'])
        fs = int(df['F_Score'])
        ms = int(df['M_Score'])
        
        if rs >= 4 and fs >= 4 and ms >= 4:
            return 'Champions' # Best customers
        elif rs >= 4 and ms >= 2:
            return 'Loyalists' # Regular spenders
        elif rs <= 2 and fs >= 4:
            return 'At Risk' # Used to buy often, quiet now
        elif rs <= 2 and fs <= 2:
            return 'Hibernating' # Lost customers
        elif rs >= 4 and fs <= 2:
            return 'New Customers'
        else:
            return 'Others'
            
    rfm['Segment'] = rfm.apply(segment_me, axis=1)
    
    # 5. Export for Dashboard
    rfm.to_csv(output_path)
    print(f"RFM Analysis complete. {len(rfm)} customers segmented into {output_path}.")
    print("\nSegment Counts:")
    print(rfm['Segment'].value_counts())

if __name__ == "__main__":
    perform_rfm_analysis()
