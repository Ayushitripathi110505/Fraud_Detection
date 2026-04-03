import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

# Get project root (one level above scripts folder)
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)  # parent folder of scripts

data_dir = os.path.join(project_root, "data")
outputs_dir = os.path.join(project_root, "outputs")
os.makedirs(outputs_dir, exist_ok=True)

# Kaggle dataset
credit_path = os.path.join(data_dir, "creditcard.csv")
if not os.path.exists(credit_path):
    raise FileNotFoundError(f"{credit_path} not found!")

credit = pd.read_csv(credit_path)
X = credit.drop('Class', axis=1)
y = credit['Class']

# Train RandomForest
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=50, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)
print("✅ ML model trained on Kaggle dataset")

# Load transactions with alerts
txn_path = os.path.join(outputs_dir, "transactions_with_alert.csv")
if not os.path.exists(txn_path):
    raise FileNotFoundError(f"{txn_path} not found! Run 02_alerts.py first.")

txn = pd.read_csv(txn_path)

# Ensure all features exist for ML
for col in X.columns:
    if col not in txn.columns:
        txn[col] = 0

# Predict fraud
txn['predicted_fraud'] = model.predict(txn[X.columns])

print("Predicted fraud counts:")
print(txn['predicted_fraud'].value_counts())

# Save final transactions
final_path = os.path.join(outputs_dir, "transactions_with_fraud.csv")
txn.to_csv(final_path, index=False)
print(f"✅ transactions_with_fraud.csv successfully saved at: {final_path}")