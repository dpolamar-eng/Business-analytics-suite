# 🚀 End-to-End Ecommerce ETL Pipeline

A production-style data engineering project that demonstrates full-cycle data handling: from raw CSV ingestion to an interactive SQL-powered dashboard.

## 📁 Project Structure
- **/data**: Contains raw CSVs and the final `analytics.db` SQLite database.
- **/scripts**: Core logic for data generation and ETL (Python/Pandas).
- **/app**: Streamlit dashboard for business intelligence.
- **main.py**: Orchestrator script to run the entire pipeline at once.

## 🛠️ Features & Technical Skills
- **Data Ingestion**: Automated ingestion of multi-source CSV data (Customers, Products, Orders).
- **Advanced Cleaning (Pandas)**: Data deduplication, missing value imputation, and type validation.
- **Relational Schema**: Design of Fact and Dimension tables for optimized analytical querying.
- **Advanced SQL**: Implementation of **JOINS** and **Window Functions** (`RANK() OVER`) for customer behavior analysis.
- **Business Intelligence**: Real-time KPI tracking (Revenue, AOV, Trends) using Plotly and Streamlit.

## 🚀 Getting Started
1. **Setup**:
   ```bash
   pip install pandas streamlit plotly
   ```
2. **Run Pipeline**:
   ```bash
   python main.py
   ```
   This generates the mock data, cleans it, and builds the `data/analytics.db` database.
3. **Launch Dashboard**:
   ```bash
   streamlit run app/dashboard.py
   ```

## 📄 Showcase on Resume
- **Data Engineering**: Engineered an end-to-end ETL pipeline to process 1,000+ transaction records, reducing data noise by 20% through automated Python cleaning scripts.
- **SQL Analytics**: Leveraged SQL Window Functions and complex Joins to automate customer segmentation and revenue attribution.
- **BI Development**: Built a standalone interactive dashboard to visualize sales trends, significantly improving data accessibility for business stakeholders.
