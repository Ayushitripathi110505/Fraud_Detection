import os
import pandas as pd

# Paths
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
outputs_dir = os.path.join(project_root, "outputs")

file_path = os.path.join(outputs_dir, "transactions_with_graph.csv")
txn = pd.read_csv(file_path)

# -------------------------
# Risk Score Logic
# -------------------------
txn['risk_score'] = 0

# ML fraud
txn.loc[txn['predicted_fraud'] == 1, 'risk_score'] += 50

# Rule-based alert
txn.loc[txn['alert'] == 1, 'risk_score'] += 30

# Graph-based fraud
txn.loc[txn['graph_flag'] == 1, 'risk_score'] += 20

print("✅ Risk score calculated")

# -------------------------
# Save
# -------------------------
output_path = os.path.join(outputs_dir, "final_fraud_dataset.csv")
txn.to_csv(output_path, index=False)

print("✅ Final dataset saved at:", output_path)