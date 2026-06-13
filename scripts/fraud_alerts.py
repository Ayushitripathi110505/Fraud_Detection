import pandas as pd

# Load transactions with ML predictions
txn = pd.read_csv("outputs/transactions_with_fraud.csv")

# Filter predicted frauds
frauds = txn[txn['predicted_fraud'] == 1]

# Keep the columns needed for prioritization
frauds = frauds[['txn_id', 'amount', 'risk_score', 'alert', 'predicted_fraud']]

# Save to CSV
fraud_alerts_path = "outputs/fraud_alerts.csv"
frauds.to_csv(fraud_alerts_path, index=False)
print(f"✅ fraud_alerts.csv saved at {fraud_alerts_path}")