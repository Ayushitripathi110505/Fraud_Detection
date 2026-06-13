import pandas as pd
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
outputs_dir = os.path.join(project_root, "outputs")

txn = pd.read_csv(os.path.join(outputs_dir, "transactions_with_fraud.csv"))

# Add fake IDs if not present
if 'customer_id' not in txn.columns:
    txn['customer_id'] = ['C' + str(i % 1000) for i in range(len(txn))]

if 'merchant_id' not in txn.columns:
    txn['merchant_id'] = ['M' + str(i % 500) for i in range(len(txn))]

# Create node files
customers = txn[['customer_id']].drop_duplicates()
merchants = txn[['merchant_id']].drop_duplicates()
transactions = txn[['txn_id', 'amount', 'predicted_fraud']]

# Create edge files
cust_txn = txn[['customer_id', 'txn_id']]
txn_merchant = txn[['txn_id', 'merchant_id']]

# Save
customers.to_csv(os.path.join(outputs_dir, "tg_customers.csv"), index=False)
merchants.to_csv(os.path.join(outputs_dir, "tg_merchants.csv"), index=False)
transactions.to_csv(os.path.join(outputs_dir, "tg_transactions.csv"), index=False)
cust_txn.to_csv(os.path.join(outputs_dir, "tg_customer_txn.csv"), index=False)
txn_merchant.to_csv(os.path.join(outputs_dir, "tg_txn_merchant.csv"), index=False)

print("✅ TigerGraph data prepared")