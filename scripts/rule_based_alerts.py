# scripts/rule_based_alerts.py
import os
import pandas as pd

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
outputs_dir = os.path.join(project_root, "outputs")
txn_fraud_path = os.path.join(outputs_dir, "transactions_with_fraud.csv")

txn = pd.read_csv(txn_fraud_path)

txn['rule_alert'] = 0
txn.loc[txn['amount'] > 10000, 'rule_alert'] = 1

if 'customer_id' in txn.columns:
    txn.loc[txn.duplicated(subset=['customer_id'], keep=False), 'rule_alert'] = 1

rule_alerts_path = os.path.join(outputs_dir, "rule_based_alerts.csv")
txn.to_csv(rule_alerts_path, index=False)
print(f"✅ Rule-based alerts saved at: {rule_alerts_path}")