import pandas as pd

# Load transactions with alerts
txn = pd.read_csv("../outputs/transactions_with_alert.csv")

# Count alerts per user
user_alerts = txn.groupby("user_id")["alert"].sum().reset_index()
user_alerts.columns = ["user_id", "alert_count"]

# Mark suspicious users
user_alerts["suspicious"] = 0
user_alerts.loc[user_alerts["alert_count"] >= 2, "suspicious"] = 1

# Save
user_alerts.to_csv("../outputs/user_risk.csv", index=False)
print("✅ Review layer completed")