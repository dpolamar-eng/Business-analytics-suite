import os
import sys

# Orchestrator Script for Customer Insights Pipeline
# Runs Data Generation -> RFM Analysis -> Ready for Dashboard

def main():
    print("==========================================")
    print("   CUSTOMER BEHAVIOR ANALYTICS PIPELINE   ")
    print("==========================================\n")

    # 1. Run Behavioral Data Generator
    print("[1/2] Generating Mock Behavioral Data...")
    from scripts.generator import generate_customer_behavior
    generate_customer_behavior()

    # 2. Run RFM Analysis
    print("\n[2/2] Running RFM Analysis (Segmenting Customers)...")
    from scripts.rfm_analysis import perform_rfm_analysis
    perform_rfm_analysis()

    print("\n" + "="*42)
    print("DONE: CUSTOMER SEGMENTATION CLOUD READY")
    print("="*42)
    print("\nTo view the analytics dashboard, run:")
    print("streamlit run app/app.py")
    print("\nCheck data/processed_customers.csv to explore the segments.")

if __name__ == "__main__":
    main()
