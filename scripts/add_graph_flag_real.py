import os
import pandas as pd

# -------------------------
# Paths
# -------------------------
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
outputs_dir = os.path.join(project_root, "outputs")

txn_path = os.path.join(outputs_dir, "transactions_with_fraud.csv")
txn = pd.read_csv(txn_path)

# -------------------------
# Step 1: Add your TigerGraph output manually
# -------------------------

# ✅ Suspicious customers from TigerGraph
graph_customers = [
    "C105","C730","C353","C596","C249","C366",
    "C756","C11","C932","C478","C936","C988"
]

# ✅ Suspicious merchants from TigerGraph
graph_merchants = [
    "M11","M353","M432","M96","M211","M418",
    "M17","M249","M488","M366","M389","M205"
]

# -------------------------
# Step 2: Create graph flags
# -------------------------

# Customer-based graph flag
if 'customer_id' in txn.columns:
    txn['graph_customer_flag'] = txn['customer_id'].isin(graph_customers).astype(int)
else:
    txn['graph_customer_flag'] = 0

# Merchant-based graph flag
if 'merchant_id' in txn.columns:
    txn['graph_merchant_flag'] = txn['merchant_id'].isin(graph_merchants).astype(int)
else:
    txn['graph_merchant_flag'] = 0

# Final graph flag (if either matches)
txn['graph_flag'] = ((txn['graph_customer_flag'] == 1) | 
                     (txn['graph_merchant_flag'] == 1)).astype(int)

print("✅ Real graph flags added")

# -------------------------
# Step 3: Save
# -------------------------
output_path = os.path.join(outputs_dir, "transactions_with_graph.csv")
txn.to_csv(output_path, index=False)

print("✅ transactions_with_graph.csv saved at:", output_path)