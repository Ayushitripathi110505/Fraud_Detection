import pandas as pd
import os

# Ensure outputs folder exists
os.makedirs("../outputs", exist_ok=True)

# Load final transactions
txn = pd.read_csv("../outputs/transactions_final.csv")

# Aggregate per user
user_alerts = txn.groupby('user_id').agg({
    'alert': 'sum',
    'predicted_fraud': 'sum'
}).reset_index()

# Mark suspicious if either alert >=1 or predicted_fraud >=1
user_alerts['suspicious'] = ((user_alerts['alert'] >= 1) | 
                             (user_alerts['predicted_fraud'] >= 1)).astype(int)

# Save
user_alerts.to_csv("../outputs/user_risk_final.csv", index=False)
print("✅ Suspicious users identified")