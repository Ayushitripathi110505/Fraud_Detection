import os
import pandas as pd

# Get script folder
script_dir = os.path.dirname(__file__)

# Define input/output paths
outputs_folder = os.path.join(script_dir, '../outputs')
os.makedirs(outputs_folder, exist_ok=True)

input_file = os.path.join(outputs_folder, 'transactions_with_risk.csv')
output_file = os.path.join(outputs_folder, 'transactions_with_alert.csv')

# Check if input exists
if not os.path.exists(input_file):
    raise FileNotFoundError(f"{input_file} not found! Run 01_risk_score.py first.")

# Load transactions with risk scores
txn = pd.read_csv(input_file)

# Rule: risk_score >= 2 → alert = 1
txn['alert'] = 0
txn.loc[txn['risk_score'] >= 2, 'alert'] = 1

# Save all columns (keep original data for ML)
txn.to_csv(output_file, index=False)

print(f"✅ Alerts generated - {output_file} ready")