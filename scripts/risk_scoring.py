import os
import pandas as pd

# Paths
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
outputs_dir = os.path.join(project_root, "outputs")

txn_path = os.path.join(outputs_dir, "transactions_with_graph.csv")
txn = pd.read_csv(txn_path)

# -----------------------------
# Create Risk Score
# -----------------------------
txn['risk_score'] = 0

# +50 if ML predicts fraud
txn.loc[txn['predicted_fraud'] == 1, 'risk_score'] += 50

# +30 if alert == 1
if 'alert' in txn.columns:
    txn.loc[txn['alert'] == 1, 'risk_score'] += 30

# +20 if graph flag
if 'graph_flag' in txn.columns:
    txn.loc[txn['graph_flag'] == 1, 'risk_score'] += 20

print("✅ Risk scoring applied")

# -----------------------------
# Categorize risk
# -----------------------------
def categorize(score):
    if score >= 70:
        return "HIGH"
    elif score >= 40:
        return "MEDIUM"
    else:
        return "LOW"

txn['risk_level'] = txn['risk_score'].apply(categorize)

# -----------------------------
# Save final output
# -----------------------------
output_path = os.path.join(outputs_dir, "final_transactions_with_risk.csv")
txn.to_csv(output_path, index=False)

print("✅ Final file saved at:", output_path)

# Show summary
print("\nRisk Level Counts:")
print(txn['risk_level'].value_counts())