# scripts/inspect_frauds.py

import pandas as pd

# Load transactions with ML predictions
txn_path = "outputs/transactions_with_fraud.csv"
txn = pd.read_csv(txn_path)

# Filter transactions predicted as fraud
frauds = txn[txn['predicted_fraud'] == 1]

# Display flagged transactions
print("🚨 Flagged fraud transactions:")
print(frauds)

# Optional: show counts
print("\nPredicted fraud counts:")
print(txn['predicted_fraud'].value_counts())