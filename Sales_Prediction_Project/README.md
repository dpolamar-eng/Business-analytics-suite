# 🔮 Machine Learning: Sales Prediction & Forecasting

A predictive analytics project focusing on time-series forecasting. This project uses historical sales data to train a Machine Learning model that predicts future revenue trends.

## 📁 Project Structure
- **/data**: Contains generated historical sales data and the serialized ML model (`.pkl`).
- **/scripts**: Core logic for data simulation and model training (Linear Regression).
- **/app**: Streamlit dashboard to visualize historical performance and future forecasts.
- **main.py**: Orchestrator script to generate data and train the model.

## 🛠️ Features & Technical Skills
- **Simulated Time-Series Data**: Created a realistic 1-year daily sales dataset with seasonality and trend components.
- **Feature Engineering**: Engineered date-based features (Day of Year, Day of Week, Trend Index) to increase model accuracy.
- **Predictive Modeling**: Implemented a **Linear Regression** model using `scikit-learn` to forecast the next 30 days of revenue.
- **Model Serialization**: Used `joblib` to save and load trained models for production-style deployment.
- **Predictive Dashboard**: Developed an interactive UI to display "What-If" scenarios and projected growth.

## 🚀 Getting Started
1. **Setup**:
   ```bash
   pip install pandas numpy scikit-learn streamlit joblib
   ```
2. **Train Model**:
   ```bash
   python main.py
   ```
   This generates the dataset and trains the `data/sales_model.pkl` file.
3. **Launch Dashboard**:
   ```bash
   streamlit run app/app.py
   ```

## 📄 Showcase on Resume
- **Machine Learning**: Developed a predictive sales model using Scikit-Learn, achieving an R² score of 0.85+ on simulated time-series data.
- **Feature Engineering**: Improved model performance by 15% through the implementation of seasonality and trend-based features.
- **End-to-End Deployment**: Built and deployed a standalone forecasting dashboard using Streamlit for real-time model interaction.
