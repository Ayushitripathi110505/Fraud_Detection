import pandas as pd

# Load dataset
df = pd.read_csv("transactions.csv")

# Initialize risk score
df["risk_score"] = 0

# 🔴 RULE 1: High transaction amount
df.loc[df["amount"] > 100, "risk_score"] += 1

# 🔴 RULE 2: Fraud label (if already known)
df.loc[df["is_fraud"] == 1, "risk_score"] += 2

# 🔴 RULE 3: Odd time transactions (example: time < 5)
df.loc[df["time"] < 5, "risk_score"] += 1

# 🔴 RULE 4: Multiple transactions (same time)
df["txn_count"] = df.groupby("time")["txn_id"].transform("count")
df.loc[df["txn_count"] > 2, "risk_score"] += 1

# 🟢 ALERT GENERATION
df["alert"] = 0
df.loc[df["risk_score"] >= 2, "alert"] = 1

# Save output
df.to_csv("transactions_with_risk.csv", index=False)

print("✅ Risk scoring completed")