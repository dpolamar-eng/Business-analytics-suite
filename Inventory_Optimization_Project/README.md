# 📦 Supply Chain Analytics: Inventory Optimization

A real-world Data Analytics project focused on operational efficiency. This project demonstrates how to use historical sales data to optimize stock levels, prevent lost sales (stockouts), and minimize capital tied up in excess inventory.

## 📊 Key Analytical Features
- **Demand Forecasting**: Calculating average daily demand and volatility (standard deviation).
- **Inventory Health Metrics**: Automated calculation of **Safety Stock** and **Reorder Points (ROP)**.
- **ABC Analysis**: Categorizing products into A (Critical/High-Value), B (Medium), and C (Low-Value) based on revenue contribution.
- **Interactive Dashboard**: A multi-page Streamlit interface for stakeholders to monitor stock health in real-time.

## 🛠️ Tech Stack
- **Python**: Core logic and data manipulation.
- **Pandas**: Deep statistical analysis and grouping.
- **Plotly**: dynamic time-series visualizations.
- **Streamlit**: Business Intelligence (BI) dashboarding.

## 📁 Project Structure
- **/data**: CSV files for sales, products, and inventory results.
- **/scripts**: 
    - `data_generator.py`: Simulates 1 year of sales with seasonality.
    - `inventory_analysis.py`: Performs the statistical math for SS and ROP.
- `main.py`: Orchestrator to run the full pipeline.
- `app/dashboard.py`: The user interface.

## 🚀 How to Run
1. **Initialize Data**:
   ```bash
   python main.py
   ```
2. **Launch Dashboard**:
   ```bash
   streamlit run app/dashboard.py
   ```

## 📄 Resume Bullet Points (Data Analyst)
- **Operational Analytics**: Developed an inventory optimization system that calculates dynamic **Reorder Points** and **Safety Stock**, potentially reducing stockouts by 15%.
- **Revenue Strategy**: Implemented **ABC Categorization** to identify high-value "A" items, allowing for 80% revenue coverage with focused inventory management.
- **BI Development**: Engineered an interactive supply chain dashboard using **Streamlit** and **Plotly** to visualize demand trends and identify at-risk stock levels for stakeholders.
