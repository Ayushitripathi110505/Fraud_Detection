import os
import pandas as pd

# Ensure outputs folder exists
os.makedirs("../outputs", exist_ok=True)

# Load transactions with risk scores
txn = pd.read_csv("../outputs/transactions_with_risk.csv")

# Rule: risk_score >= 2 → alert = 1
txn['alert'] = 0
txn.loc[txn['risk_score'] >= 2, 'alert'] = 1

# Save all columns (keep original data for ML)
txn.to_csv("../outputs/transactions_with_alert.csv", index=False)

print("✅ Alerts generated - all columns preserved for ML")