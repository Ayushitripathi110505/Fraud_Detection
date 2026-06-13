import pandas as pd
import numpy as np
import os

# Paths
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
data_dir = os.path.join(project_root, "data")
outputs_dir = os.path.join(project_root, "outputs")
os.makedirs(outputs_dir, exist_ok=True)

# Load your base transactions CSV
base_txn_path = os.path.join(data_dir, "transactions.csv")  # your small CSV
txn = pd.read_csv(base_txn_path)

# Load Kaggle dataset
credit_path = os.path.join(data_dir, "creditcard.csv")
credit = pd.read_csv(credit_path)

# Randomly assign V1-V28, Time, Amount from Kaggle rows
feature_cols = ['Time'] + [f'V{i}' for i in range(1,29)] + ['Amount']
for col in feature_cols:
    txn[col] = np.random.choice(credit[col], size=len(txn))

# Ensure 'alert' column exists (example: all zeros)
if 'alert' not in txn.columns:
    txn['alert'] = 0

# Save updated transactions CSV for ML
prepared_txn_path = os.path.join(outputs_dir, "transactions_ready.csv")
txn.to_csv(prepared_txn_path, index=False)
print(f"✅ transactions_ready.csv created with V1–V28 features at: {prepared_txn_path}")