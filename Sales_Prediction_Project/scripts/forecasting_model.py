import pandas as pd
import numpy as np
import os
import joblib # For saving the trained model
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from datetime import datetime, timedelta

# Machine Learning: Forecasting Model Logic
# This script predicts the next 30 days of sales.

def train_forecasting_model(input_path='data/daily_sales.csv', model_path='data/sales_model.pkl'):
    print("Training Forecasting Model...")
    df = pd.read_csv(input_path)
    df['date'] = pd.to_datetime(df['date'])
    
    # 1. Feature Engineering (Day of Year, Day of Week, Trend Index)
    df['day_of_year'] = df['date'].dt.dayofyear
    df['day_of_week'] = df['date'].dt.dayofweek
    df['trend_index'] = np.arange(len(df)) # The core time-series feature
    
    # 2. Train/Test Split
    X = df[['day_of_year', 'day_of_week', 'trend_index']]
    y = df['revenue']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # 3. Model Building (Linear Regression - the 'Strong Basic')
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # 4. Save Model for Dashboard
    if not os.path.exists('data'):
        os.makedirs('data')
    joblib.dump(model, model_path)
    print(f"Model saved as {model_path}. Predictor ready!")
    
    # 5. Accuracy Metric for Resume
    score = model.score(X_test, y_test)
    print(f"Model Accuracy (R2 Score): {score:.4f}")

if __name__ == "__main__":
    train_forecasting_model()
