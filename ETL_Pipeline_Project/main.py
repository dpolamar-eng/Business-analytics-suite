import os
import sys

# Orchestrator Script for ETL Pipeline
# Runs Data Generation -> ETL -> Instructions for Dashboard

def main():
    print("========================================")
    print("   DATA SCIENCE PIPELINE ORCHESTRATOR   ")
    print("========================================\n")

    # 1. Run Data Generator
    print("[1/2] Generating Mock Data...")
    from scripts.data_generator import generate_raw_data
    generate_raw_data()

    # 2. Run ETL Pipeline
    print("\n[2/2] Running ETL Pipeline...")
    from scripts.etl_pipeline import run_etl
    run_etl()

    print("\n" + "="*40)
    print("DONE: PROJECT READY")
    print("="*40)
    print("\nTo view the dashboard, run:")
    print("streamlit run app/dashboard.py")
    print("\nCheck data/analytics.db to explore the SQL database.")

if __name__ == "__main__":
    main()
