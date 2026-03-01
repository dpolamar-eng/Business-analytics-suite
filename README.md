# Business Analytics Suite Portfolio 🚀

A comprehensive, production-ready portfolio showcasing end-to-end data expertise—from **Engineering** and **Analytics** to **Machine Learning**.

## 🏆 High-Impact Projects

### 1. 📊 End-to-End E-commerce ETL Pipeline
*   **Role**: Data Engineer
*   **Tech**: Python (Pandas), SQL (SQLite), Streamlit.
*   **Key Skills**: Automated data cleaning, Relational Schema Design, SQL Window Functions (`RANK() OVER`).
*   **Location**: [`/ETL_Pipeline_Project`](./ETL_Pipeline_Project)

### 🧠 2. Customer Behavioral Analysis (RFM)
*   **Role**: Data Analyst
*   **Tech**: Python, Statistical Quantiles, Plotly, Streamlit.
*   **Key Skills**: Customer segmentation (Champions, At-Risk), Behavioral Analytics, Business Growth Strategy.
*   **Location**: [`/Customer_Insights_Project`](./Customer_Insights_Project)

### 🔮 3. Machine Learning: Sales Forecasting
*   **Role**: Junior Data Scientist
*   **Tech**: Scikit-Learn (Linear Regression), NumPy, Time-Series Analysis.
*   **Key Skills**: Trend forecasting, Feature Engineering (Seasonality), Predictive Modeling (90-day projections).
*   **Location**: [`/Sales_Prediction_Project`](./Sales_Prediction_Project)

### 📦 4. Supply Chain: Inventory Optimization
*   **Role**: Operations Analyst
*   **Tech**: Python (Pandas), Plotly, Streamlit.
*   **Key Skills**: Safety Stock calculation, Reorder Point (ROP) logic, ABC Categorization.
*   **Location**: [`/Inventory_Optimization_Project`](./Inventory_Optimization_Project)

## 🛠️ Technology Stack
*   **Languages**: Python 3.8+, SQL (SQLite)
*   **Data Engineering**: Pandas, NumPy, ETL Pipelines
*   **Machine Learning**: Scikit-Learn (Linear Regression, RFM Analysis)
*   **Visualization**: Plotly, Streamlit
*   **Tools**: Joblib (Model Serialization), Git

---

## 🏗️ Folder Structure
```bash
Business-analytics-suite
├── Customer_Insights_Project   # Analyze: Segmenting customers using RFM (Recency, Frequency, Monetary)
├── ETL_Pipeline_Project       # Build: Simulated e-commerce ETL flow into SQLite
├── Inventory_Optimization_Project # Optimize: Supply Chain metrics & safety stock calculation
├── Sales_Prediction_Project    # Predict: Time-series forecasting for revenue
└── requirements.txt            # Project dependencies
```

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/dpolamar-eng/Business-analytics-suite.git
cd Business-analytics-suite
```

### 2. Setup Environment
It is recommended to use a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Run the Projects
Each project has a `main.py` to generate/process data and a Streamlit app in the `app/` folder.

| Project | Data Processing | Dashboard Command |
| :--- | :--- | :--- |
| **ETL Pipeline** | `python ETL_Pipeline_Project/main.py` | `streamlit run ETL_Pipeline_Project/app/dashboard.py` |
| **Customer Insights** | `python Customer_Insights_Project/main.py` | `streamlit run Customer_Insights_Project/app/app.py` |
| **Sales Prediction** | `python Sales_Prediction_Project/main.py` | `streamlit run Sales_Prediction_Project/app/app.py` |
| **Inventory Optimization** | `python Inventory_Optimization_Project/main.py` | `streamlit run Inventory_Optimization_Project/app/dashboard.py` |

---

 ## ✍️ Author & Credits

- **Developed by:** Disha Polamarasetti
- **Role:** Data Science Student |Web Development, AI & ML Enthusiast
- **Objective**:The objective of this project is to demonstrate end-to-end data proficiency through automated ETL pipelines, predictive modeling, and operational optimization.It aims to provide actionable business intelligence that drives customer retention, accurate revenue forecasting, and supply chain efficiency.
- **Contact:**[GitHub](https://github.com/dpolamar-eng) | [LinkedIn Profile](https://www.linkedin.com/in/disha-pol)

---
*Built with ❤️ to demonstrate comprehensive Data Science proficiency.*
