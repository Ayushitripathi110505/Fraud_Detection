import pandas as pd

# Load transactions with alerts and ML predictions
txn = pd.read_csv("../outputs/transactions_final.csv")

# Final fraud decision: either rule-based alert or ML predicted fraud
txn['final_fraud'] = 0
txn.loc[(txn['alert'] == 1) | (txn['predicted_fraud'] == 1), 'final_fraud'] = 1

# Save the hybrid final file
txn.to_csv("../outputs/transactions_hybrid_final.csv", index=False)
print("✅ Hybrid final fraud column added")