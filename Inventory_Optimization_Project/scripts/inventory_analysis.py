import pandas as pd
import numpy as np
import os

def run_inventory_analysis():
    print("Running Inventory & Supply Chain Analysis...")
    
    # 1. Load Data
    df_sales = pd.read_csv('data/sales_history.csv')
    df_products = pd.read_csv('data/products.csv')
    df_inventory = pd.read_csv('data/current_inventory.csv')
    
    # Pre-process dates
    df_sales['date'] = pd.to_datetime(df_sales['date'])
    
    # 2. Calculate Demand Metrics per Product
    # We want average daily demand and standard deviation
    metrics = df_sales.groupby('product_id')['units_sold'].agg(['mean', 'std']).reset_index()
    metrics.columns = ['product_id', 'avg_daily_demand', 'std_dev_demand']
    
    # 3. Merge with Product Info (Lead Times)
    analysis = pd.merge(metrics, df_products, on='product_id')
    
    # 4. Calculate Inventory KPIs
    # Safety Stock = Z-score (1.65 for 95%) * Std Dev * SQRT(Lead Time)
    Z = 1.65
    analysis['safety_stock'] = np.ceil(Z * analysis['std_dev_demand'] * np.sqrt(analysis['lead_time_days']))
    
    # Reorder Point (ROP) = (Avg Demand * Lead Time) + Safety Stock
    analysis['reorder_point'] = np.ceil((analysis['avg_daily_demand'] * analysis['lead_time_days']) + analysis['safety_stock'])
    
    # 5. Check Current Health
    analysis = pd.merge(analysis, df_inventory, on='product_id')
    
    # Status Logic
    def get_status(row):
        if row['current_stock'] <= 0:
            return 'OUT OF STOCK'
        elif row['current_stock'] <= row['reorder_point']:
            return 'ORDER NOW'
        elif row['current_stock'] <= (row['reorder_point'] * 1.5):
            return 'WATCHLIST'
        else:
            return 'HEALTHY'
            
    analysis['inventory_status'] = analysis.apply(get_status, axis=1)
    
    # 6. ABC Analysis (Categorization by Value)
    # A = High value (80% of revenue), B = medium, C = low
    product_revenue = df_sales.groupby('product_id')['revenue'].sum().sort_values(ascending=False).reset_index()
    product_revenue['cum_revenue_pct'] = product_revenue['revenue'].cumsum() / product_revenue['revenue'].sum()
    
    def abc_mapping(pct):
        if pct <= 0.7: return 'A (Critical)'
        elif pct <= 0.9: return 'B (Medium)'
        else: return 'C (Low)'
        
    product_revenue['abc_category'] = product_revenue['cum_revenue_pct'].apply(abc_mapping)
    
    # Full Merge
    final_report = pd.merge(analysis, product_revenue[['product_id', 'abc_category', 'revenue']], on='product_id')
    
    # 7. Generate Smart Recommendations
    def get_recommendation(row):
        if row['inventory_status'] == 'OUT OF STOCK':
            return f"CRITICAL: Restock {row['name']} immediately. Lost revenue: ${row['avg_daily_demand'] * row['unit_cost'] * 1.5:.2f}/day."
        elif row['inventory_status'] == 'ORDER NOW':
            if 'A' in row['abc_category']:
                return f"PRIORITY: High-value item {row['name']} below reorder point. Place order today."
            return f"ROUTINE: Restock {row['name']} to maintain safety stock levels."
        elif row['inventory_status'] == 'HEALTHY' and row['current_stock'] > (row['reorder_point'] * 3):
             return f"OPTIMIZE: Overstock detected for {row['name']}. Consider reducing future order quantities."
        return "No action required. Monitoring demand."

    final_report['smart_recommendation'] = final_report.apply(get_recommendation, axis=1)
    
    # Save Results
    final_report.to_csv('data/inventory_analysis_results.csv', index=False)
    print("Analysis Complete! Results saved to data/inventory_analysis_results.csv")
    
    return final_report

if __name__ == "__main__":
    if os.path.exists('data/sales_history.csv'):
        run_inventory_analysis()
    else:
        print("Error: Run data_generator.py first!")
