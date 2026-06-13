# scripts/save_fraud_alerts.py

import pandas as pd

# Load transactions with ML predictions
txn_path = "outputs/transactions_with_fraud.csv"
txn = pd.read_csv(txn_path)

# Filter flagged frauds
frauds = txn[txn['predicted_fraud'] == 1]

# Save to CSV
fraud_alerts_path = "outputs/fraud_alerts.csv"
frauds.to_csv(fraud_alerts_path, index=False)

print(f"✅ fraud_alerts.csv saved at: {fraud_alerts_path}")