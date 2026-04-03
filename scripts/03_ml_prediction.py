import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# Ensure outputs folder exists
os.makedirs("../outputs", exist_ok=True)

# Load Kaggle dataset
credit = pd.read_csv("../data/creditcard.csv")

# Use only 'Amount' as feature for simplicity
X = credit[['Amount']]
y = credit['Class']

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Load your transactions with alerts
txn = pd.read_csv("../outputs/transactions_with_alert.csv")

# Ensure 'amount' exists
if 'amount' not in txn.columns:
    raise ValueError("Your transactions file must contain 'amount' column")

# Predict fraud
txn['predicted_fraud'] = model.predict(txn[['amount']])

# Save final transactions
txn.to_csv("../outputs/transactions_final.csv", index=False)
print("✅ ML predictions added - transactions_final.csv ready")