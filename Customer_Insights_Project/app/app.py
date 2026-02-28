import streamlit as st
import pandas as pd
import plotly.express as px
import os

# Set UI Configuration
st.set_page_config(page_title="Customer Insights Dashboard", layout="wide")

st.title("📊 Customer Behavior & RFM Analysis Dashboard")
st.markdown("---")

# 1. Load Processed Data
data_path = 'data/processed_customers.csv'
if not os.path.exists(data_path):
    st.error(f"Processed data not found at {data_path}. Please run the generator and analysis script first!")
    st.stop()

rfm = pd.read_csv(data_path)

# 2. Key Metrics Visualization
# Calculating average scores for each category
avg_recency = rfm['Recency'].mean()
avg_freq = rfm['Frequency'].mean()
avg_monetary = rfm['Monetary'].mean()

col1, col2, col3 = st.columns(3)
col1.metric("Average Recency (Days)", f"{avg_recency:.1f}")
col2.metric("Average Frequency (Orders)", f"{avg_freq:.1f}")
col3.metric("Average Order Value ($)", f"${avg_monetary/avg_freq:.2f}")

st.markdown("---")

# 3. Customer Segments Visualization
st.subheader("Customer Segment Distribution")
st.write("Below is how your customers are grouped based on their RFM performance.")

segment_counts = rfm['Segment'].value_counts().reset_index()
segment_counts.columns = ['Segment', 'Count']

# Donut Chart for Segments
fig_pie = px.pie(segment_counts, names='Segment', values='Count', hole=0.4, title="Customer Segments Breakdown",
                 color_discrete_sequence=px.colors.sequential.RdBu)
st.plotly_chart(fig_pie, use_container_width=True)

# 4. Scatter Plot: Recency vs Monetary (Showing the Story)
st.subheader("Customer Story: Recency vs Monetary")
st.write("Champions (recently active + high spend) are in the top right. At-Risk (high spend but silent) are bottom right.")

fig_scatter = px.scatter(rfm, x='Recency', y='Monetary', color='Segment', size='Frequency', 
                         hover_data=['customer_id'], title="Customer Segmentation Overview",
                         labels={'Recency': 'Days Since Last Order', 'Monetary': 'Total Spent ($)'})
st.plotly_chart(fig_scatter, use_container_width=True)

# 5. Segment Summary Table
st.subheader("Segment Analysis Table")
st.write("Summary metrics for each segment to guide business strategy.")

segment_summary = rfm.groupby('Segment').agg({
    'Recency': 'mean',
    'Frequency': 'mean',
    'Monetary': 'mean',
    'customer_id': 'count'
}).rename(columns={'customer_id': 'Total Customers'}).round(2)

st.table(segment_summary)

# 6. Actionable Insights Section (The "Strong Data Analyst" touch)
st.markdown("---")
st.subheader("💡 Strategic Insights for Stakeholders")
insights = {
    'Champions': "Best customers! Rewards program & early access for new launches works best.",
    'At Risk': "Send a re-engagement email with a heavy discount code (20% off) ASAP.",
    'Loyalists': "Offer a loyalty points program to keep them engaged without needing discounts.",
    'New Customers': "Send a 'Welcome' survey + a discount on their 2nd purchase to build loyalty.",
    'Hibernating': "Lowest priority. Consider a one-time 'We Miss You' mass email."
}

for seg, text in insights.items():
    st.info(f"**{seg}:** {text}")

st.markdown("---")
st.write("Built with Python (Pandas + Plotly) for a strong Data Analyst portfolio.")
