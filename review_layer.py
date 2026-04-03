import pandas as pd

# Load data
txn = pd.read_csv("transactions_with_risk.csv")
user_txn = pd.read_csv("user_txn.csv")

# Merge user with transactions
df = pd.merge(user_txn, txn, on="txn_id")

# Count alerts per user
user_alerts = df.groupby("user_id")["alert"].sum().reset_index()

# Rename column
user_alerts.columns = ["user_id", "alert_count"]

# Mark suspicious users
user_alerts["suspicious"] = 0
user_alerts.loc[user_alerts["alert_count"] >= 2, "suspicious"] = 1

# Save result
user_alerts.to_csv("user_risk.csv", index=False)

print("✅ Review layer completed")