import pandas as pd
import os

# Ensure outputs folder exists
os.makedirs("../outputs", exist_ok=True)

# Load transactions and user mapping
txn = pd.read_csv("data/transactions.csv")
user_txn = pd.read_csv("data/user_txn.csv")  # must contain txn_id,user_id

# Merge user_id into transactions
txn = pd.merge(txn, user_txn, on="txn_id")

# Initialize risk_score
txn['risk_score'] = 0

# Rule 1: amount > 200
txn.loc[txn['amount'] > 200, 'risk_score'] += 1

# Rule 2: odd hour transactions (before 6am or after 10pm)
txn['time'] = pd.to_datetime(txn['time'])
txn['hour'] = txn['time'].dt.hour
txn.loc[(txn['hour'] < 6) | (txn['hour'] > 22), 'risk_score'] += 1

# Rule 3: multiple transactions within 5 minutes per user
txn = txn.sort_values(['user_id', 'time'])
txn['prev_time'] = txn.groupby('user_id')['time'].shift(1)
txn['diff_min'] = (txn['time'] - txn['prev_time']).dt.total_seconds() / 60
txn.loc[txn['diff_min'] <= 5, 'risk_score'] += 1

# Save output (keep amount for ML)
txn.to_csv("../outputs/transactions_with_risk.csv", index=False)
print("✅ Risk scores calculated - transactions_with_risk.csv ready")