import os
import pandas as pd

# Paths
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
outputs_dir = os.path.join(project_root, "outputs")

txn_path = os.path.join(outputs_dir, "transactions_with_fraud.csv")
txn = pd.read_csv(txn_path)

# -----------------------------
# Simulate graph-based fraud flag
# -----------------------------
# (Later you can replace this with real TigerGraph output)

# Example: mark some customers as suspicious
if 'customer_id' in txn.columns:
    suspicious_customers = txn[txn['predicted_fraud'] == 1]['customer_id'].unique()
    txn['graph_flag'] = txn['customer_id'].isin(suspicious_customers).astype(int)
else:
    txn['graph_flag'] = 0

print("✅ Graph flag added")

# Save updated file
output_path = os.path.join(outputs_dir, "transactions_with_graph.csv")
txn.to_csv(output_path, index=False)

print("✅ transactions_with_graph.csv saved at:", output_path)