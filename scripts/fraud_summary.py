# scripts/fraud_summary.py

import pandas as pd

# Load transactions
txn_path = "outputs/transactions_with_fraud.csv"
txn = pd.read_csv(txn_path)

# Summary counts
print("Predicted fraud counts:")
print(txn['predicted_fraud'].value_counts())

# Optional: show risk scores for flagged frauds
frauds = txn[txn['predicted_fraud'] == 1]
print("\nRisk scores for flagged frauds:")
print(frauds[['txn_id', 'risk_score', 'alert', 'predicted_fraud']])