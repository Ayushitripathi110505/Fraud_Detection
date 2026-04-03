import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Ensure outputs folder exists
os.makedirs("../outputs", exist_ok=True)

# Load transactions with alerts
txn = pd.read_csv("../outputs/transactions_with_alert.csv")

# Create numeric features for ML (your available columns)
# You can use 'amount', 'risk_score', 'alert' (already numeric)
features = ['amount', 'risk_score', 'alert']

# Train a small local ML model (predicts "predicted_fraud" based on these features)
# Here we just simulate labels (for demo purposes) using risk_score >= 2 as target
y = (txn['risk_score'] >= 2).astype(int)  # target for demonstration
X = txn[features]

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# Predict
txn['predicted_fraud'] = model.predict(X)

# Save final transactions
txn.to_csv("../outputs/transactions_final.csv", index=False)
print("✅ ML predictions added - transactions_final.csv ready")