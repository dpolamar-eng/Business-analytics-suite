# 🧠 Customer Behavioral Analysis & RFM Segmentation

A premium Data Analyst project demonstrating how to transform raw transaction data into **actionable business segments** (Champions, At-Risk, etc.) using behavioral analytics techniques.

## 🏗️ Project Architecture
- **/data**: Raw transaction logs and processed RFM customer records.
- **/scripts**: Core analytical logic:
    - `generator.py`: Simulates realistic buying behavior for 250+ customers.
    - `rfm_analysis.py`: Calculates Recency, Frequency, and Monetary scores using statistical quantiles.
- **/app**: Streamlit-powered dashboard for identifying customer segments and strategic insights.

## 🛠️ Features & Technical Skills
- **Behavioral Analytics**: Implementation of the **RFM Framework** (industry standard for loyalty analysis).
- **Statistical Segmentation**: Using **Quantiles (`pd.qcut`)** to rank customers fairly based on their actual relative performance.
- **Business Intelligence**: Not just showing charts, but providing **Stakeholder Strategies** (e.g., how to re-engage "At-Risk" users).
- **Advanced Python/Pandas**: Complex groupby aggregations, custom mapping functions, and type-safe data handling.
- **Storytelling with Plotly**: Highlighting patterns via scatter plots where size represents frequency and color represents segment.

## 🚀 Getting Started
1. **Setup**:
   ```bash
   pip install pandas streamlit plotly
   ```
2. **Run Pipeline**:
   ```bash
   python main.py
   ```
   This generates the mock behavioral data, performs the RFM math, and prepares the dashboard inputs.
3. **Launch Dashboard**:
   ```bash
   streamlit run app/app.py
   ```

---

## 📄 Showcase on Resume (Power Bullets)
- **Customer Segmentation**: Developed a full-cycle behavioral analysis project using the **RFM (Recency, Frequency, Monetary) framework**, segmenting 250+ customers into 5 actionable business groups.
- **Data Engineering**: Engineered an automated Python script to process raw transaction logs and calculate customer lifetime value (CLV) metrics using advanced Pandas aggregations.
- **Strategic BI**: Built an interactive analytics dashboard with **Stakeholder-focused KPIs**, providing specific re-engagement strategies for "At-Risk" segments to prevent churn.
- **Statistical Ranking**: Applied **Quantile-based ranking** to ensure unbiased segment comparisons, improving the accuracy of customer loyalty identification.
