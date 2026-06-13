# File: scripts/prioritize_frauds.py

import pandas as pd
import os

outputs_dir = "outputs"
fraud_alerts_path = os.path.join(outputs_dir, "fraud_alerts.csv")

# Load flagged frauds
frauds = pd.read_csv(fraud_alerts_path)

# Sort by risk_score and amount (descending)
frauds_sorted = frauds.sort_values(by=['risk_score', 'amount'], ascending=False)

# Save a prioritized investigation file
prioritized_path = os.path.join(outputs_dir, "fraud_priority_list.csv")
frauds_sorted.to_csv(prioritized_path, index=False)

print(f"✅ Fraud priority list created at: {prioritized_path}")
print(frauds_sorted.head(10))  # Show top 10 transactions for quick review