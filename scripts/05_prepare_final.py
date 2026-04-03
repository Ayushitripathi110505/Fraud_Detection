import pandas as pd
import os

# Ensure outputs folder exists
os.makedirs("../outputs", exist_ok=True)

# Load risk + alerts + ML predictions
risk_txn = pd.read_csv("../outputs/transactions_with_risk.csv")
alerts_txn = pd.read_csv("../outputs/transactions_with_alert.csv")
ml_txn = pd.read_csv("../outputs/transactions_with_fraud.csv")

# Merge everything on txn_id
final_txn = risk_txn.merge(alerts_txn[['txn_id','alert']], on='txn_id', how='left') \
                     .merge(ml_txn[['txn_id','predicted_fraud']], on='txn_id', how='left')

# Fill missing predicted_fraud with 0
final_txn['predicted_fraud'] = final_txn['predicted_fraud'].fillna(0).astype(int)

# Save final dataset
final_txn.to_csv("../outputs/transactions_final.csv", index=False)
print("✅ Final transactions dataset ready with risk_score, alert, and ML prediction")