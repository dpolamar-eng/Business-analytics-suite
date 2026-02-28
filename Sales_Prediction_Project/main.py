import os
import sys

# Orchestrator Script for Sales Prediction Pipeline
# Runs Data Generation -> Model Training -> Dashboard Ready

def main():
    print("==========================================")
    print("   SALES PREDICTION & FORECASTING ML   ")
    print("==========================================\n")

    # 1. Run Historical Data Generator
    print("[1/2] Generating Historical Sales Data...")
    from scripts.generator import generate_historical_sales
    generate_historical_sales('data/daily_sales.csv')

    # 2. Train ML Model
    print("\n[2/2] Training Forecasting Model (Scikit-Learn)...")
    from scripts.forecasting_model import train_forecasting_model
    train_forecasting_model('data/daily_sales.csv', 'data/sales_model.pkl')

    print("\n" + "="*42)
    print("DONE: PREDICTIVE MODEL CLOUD READY")
    print("="*42)
    print("\nTo view the forecast dashboard, run:")
    print("streamlit run app/app.py")
    print("\nCheck data/sales_model.pkl to explore the trained model.")

if __name__ == "__main__":
    main()
