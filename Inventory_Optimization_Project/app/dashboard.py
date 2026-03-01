import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# Set Page Config
st.set_page_config(page_title="Supply Chain Analytics Dashboard", layout="wide")

# Title
st.title("📦 Supply Chain & Inventory Optimization")
st.markdown("""
This dashboard identifies **Reorder Points**, **Safety Stock**, and **ABC Categorization** to minimize stockouts and reduce overstock costs.
""")

# Load Data
@st.cache_data
def load_data():
    if not os.path.exists('data/inventory_analysis_results.csv'):
        return None
    return pd.read_csv('data/inventory_analysis_results.csv')

@st.cache_data
def load_sales():
    return pd.read_csv('data/sales_history.csv')

df = load_data()
df_sales = load_sales()

if df is None:
    st.warning("⚠️ No analysis data found. Please run the scripts first.")
else:
    # --- EXECUTIVE INSIGHTS (New Professional Touch) ---
    with st.expander("💡 Executive Insights & Smart Recommendations", expanded=True):
        st.markdown("### Top Priority Actions")
        critical_alerts = df[df['inventory_status'].isin(['ORDER NOW', 'OUT OF STOCK'])]
        
        if not critical_alerts.empty:
            for _, row in critical_alerts.sort_values(by='abc_category').iterrows():
                if row['inventory_status'] == 'OUT OF STOCK':
                    st.error(row['smart_recommendation'])
                elif 'A' in row['abc_category']:
                    st.warning(row['smart_recommendation'])
                else:
                    st.info(row['smart_recommendation'])
        else:
            st.success("All stock levels healthy. No immediate actions required.")
    
    st.divider()

    # --- TOP ROW: KPIs ---
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_value = (df['current_stock'] * df['unit_cost']).sum()
        st.metric("Total Inventory Value", f"${total_value:,.2f}")
        
    with col2:
        to_order = df[df['inventory_status'] == 'ORDER NOW'].shape[0]
        st.metric("Products to Reorder", to_order, delta=to_order, delta_color="inverse")
        
    with col3:
        avg_lead_time = df['lead_time_days'].mean()
        st.metric("Avg Lead Time", f"{avg_lead_time:.1f} Days")
        
    with col4:
        out_of_stock = df[df['inventory_status'] == 'OUT OF STOCK'].shape[0]
        st.metric("Out of Stock Items", out_of_stock)

    st.divider()

    # --- MIDDLE ROW: Health Table & ABC Analysis ---
    left_col, right_col = st.columns([2, 1])

    with left_col:
        st.subheader("📋 Inventory Health Status")
        # Color coding the status
        def color_status(val):
            color = 'white'
            if val == 'ORDER NOW': color = '#FFA07A' # Light Salmon
            elif val == 'OUT OF STOCK': color = '#FF4B4B' # Red
            elif val == 'HEALTHY': color = '#90EE90' # Light Green
            return f'background-color: {color}'

        display_cols = ['name', 'category', 'current_stock', 'reorder_point', 'safety_stock', 'inventory_status', 'abc_category']
        st.dataframe(df[display_cols].style.applymap(color_status, subset=['inventory_status']), use_container_width=True)

    with right_col:
        st.subheader("📊 ABC Analysis (Revenue Focus)")
        st.write("A = High Value, B = Medium, C = Low")
        fig_abc = px.pie(df, values='revenue', names='abc_category', 
                         color='abc_category',
                         color_discrete_map={'A (Critical)': '#0083B8', 'B (Medium)': '#7AEEFF', 'C (Low)': '#E0F9FF'},
                         hole=0.4)
        st.plotly_chart(fig_abc, use_container_width=True)

    st.divider()

    # --- BOTTOM ROW: Demand Analysis ---
    st.subheader("📈 Historical Demand & Forecasting Indicators")
    
    selected_product = st.selectbox("Select a Product to Analyze Trends", df['name'].unique())
    prod_id = df[df['name'] == selected_product]['product_id'].values[0]
    
    # Filter sales
    prod_sales = df_sales[df_sales['product_id'] == prod_id].copy()
    prod_sales['date'] = pd.to_datetime(prod_sales['date'])
    prod_sales = prod_sales.sort_values('date')
    
    # Calculate rolling average
    prod_sales['7d_rolling_avg'] = prod_sales['units_sold'].rolling(window=7).mean()

    fig_trends = go.Figure()
    fig_trends.add_trace(go.Scatter(x=prod_sales['date'], y=prod_sales['units_sold'], mode='lines', name='Daily Units Sold', line=dict(color='lightgray', width=1)))
    fig_trends.add_trace(go.Scatter(x=prod_sales['date'], y=prod_sales['7d_rolling_avg'], mode='lines', name='7-Day Demand Trend', line=dict(color='#0083B8', width=3)))
    
    # Add ROP Line
    rop_val = df[df['product_id'] == prod_id]['reorder_point'].values[0]
    fig_trends.add_hline(y=rop_val, line_dash="dash", line_color="red", annotation_text=f"Reorder Point: {rop_val}")

    fig_trends.update_layout(title=f"Demand Trends for {selected_product}", xaxis_title="Date", yaxis_title="Units")
    st.plotly_chart(fig_trends, use_container_width=True)

    # Footer
    st.markdown("---")
    st.caption("Built for Portfolio Showcase • Supply Chain Data Analysis Project")
