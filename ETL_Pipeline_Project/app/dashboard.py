import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import plotly.graph_objects as go
import time
import os

# --- STYLING ---
st.set_page_config(page_title="Data Portfolio | Ecommerce Analytics", layout="wide")

# Custom CSS for a professional look
st.markdown("""
<style>
    .main { background-color: #0e1117; }
    .stMetric { background-color: #161b22; border: 1px solid #30363d; padding: 15px; border-radius: 10px; }
    h1, h2, h3 { color: #58a6ff; }
</style>
""", unsafe_allow_html=True)

st.title("📈 E-commerce Portfolio Dashboard")
st.markdown("---")

# Database Path (Relative to project root)
DB_PATH = os.path.join(os.path.dirname(__file__), '../data/analytics.db')

def get_connection():
    if not os.path.exists(DB_PATH):
        st.error(f"Database not found at {DB_PATH}. Please run the ETL pipeline first!")
        return None
    return sqlite3.connect(DB_PATH)

conn = get_connection()

if conn:
    # Sidebar Info
    st.sidebar.image("https://cdn-icons-png.flaticon.com/512/2103/2103633.png", width=80)
    st.sidebar.title("Analytical Features")
    st.sidebar.info("""
    This project demonstrates:
    1. **SQL Joins**: Sales merged with Product metadata.
    2. **Window Functions**: Customer ranking by revenue.
    3. **Pandas ETL**: Automated cleaning & type conversion.
    """)

    # --- SQL QUERIES ---
    # 1. KPIs
    df_metrics = pd.read_sql("SELECT SUM(revenue) as total_rev, COUNT(*) as total_orders FROM fact_sales", conn)
    
    # 2. Daily Sales Trend
    df_trend = pd.read_sql("SELECT order_date, SUM(revenue) as daily_rev FROM fact_sales GROUP BY order_date ORDER BY order_date", conn)
    
    # 3. Category Breakdown
    df_cat = pd.read_sql("SELECT category, SUM(revenue) as rev FROM fact_sales GROUP BY category", conn)
    
    # 4. Top Customers (Window Function)
    query_top = """
    SELECT 
        customer_id, 
        printf('$%.2f', SUM(revenue)) as total_spent,
        RANK() OVER (ORDER BY SUM(revenue) DESC) as rank
    FROM fact_sales
    GROUP BY customer_id
    LIMIT 10
    """
    df_top = pd.read_sql(query_top, conn)

    # --- DISPLAY METRICS ---
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Revenue", f"${df_metrics['total_rev'][0]:,.2f}")
    c2.metric("Orders Processed", f"{df_metrics['total_orders'][0]}")
    c3.metric("Avg Order Value", f"${df_metrics['total_rev'][0]/df_metrics['total_orders'][0]:,.2f}")

    st.markdown("### 📊 Business Intelligence Insights")
    
    col_a, col_b = st.columns(2)
    
    with col_a:
        fig_line = px.line(df_trend, x='order_date', y='daily_rev', title="Revenue Trend over Time",
                           line_shape="spline", template="plotly_dark")
        st.plotly_chart(fig_line, use_container_width=True)
        
    with col_b:
        fig_pie = px.pie(df_cat, values='rev', names='category', title="Revenue by Category",
                         hole=0.4, template="plotly_dark")
        st.plotly_chart(fig_pie, use_container_width=True)

    st.markdown("### 🏆 Customer Value Ranking (SQL Window Function Implementation)")
    st.write("Below is the result of a `RANK() OVER` window function executed directly in SQL.")
    st.dataframe(df_top, use_container_width=True)

    # Sidebar control for Real-Time Simulation
    st.sidebar.markdown("---")
    st.sidebar.subheader("🚀 Live Simulation")
    live_mode = st.sidebar.toggle("Enable Real-Time Refresh")
    if live_mode:
        st.sidebar.success("Dashboard is LIVE & Syncing...")
        time.sleep(5)
        st.rerun()

    conn.close()
