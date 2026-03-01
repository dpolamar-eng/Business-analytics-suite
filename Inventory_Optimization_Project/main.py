import os
import sys
import logging
from datetime import datetime

# Setup Professional Logging
os.makedirs('logs', exist_ok=True)
logging.basicConfig(
    filename=f'logs/pipeline_{datetime.now().strftime("%Y%m%d")}.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# Add scripts folder to path
sys.path.append(os.path.abspath('scripts'))

from data_generator import generate_inventory_data
from inventory_analysis import run_inventory_analysis
from data_quality import validate_data

def main():
    print("Starting Supply Chain Optimization Pipeline...")
    logging.info("Pipeline Execution Started")
    
    # 1. Generate Data
    generate_inventory_data()
    logging.info("Data Generation Complete")
    
    # 2. Data Quality Check
    if not validate_data():
        logging.error("Data Quality Check Failed. Stopping Pipeline.")
        return
    logging.info("Data Quality Check Passed")
    
    # 3. Run Analysis
    run_inventory_analysis()
    logging.info("Inventory Analysis Complete")
    
    print("\nPipeline Finished! Logs saved to logs/ directory.")
    print("   streamlit run app/dashboard.py")

if __name__ == "__main__":
    main()
