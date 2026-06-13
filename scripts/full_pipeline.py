# scripts/full_pipeline.py

import os
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from fpdf import FPDF

# ------------------------
# Paths
# ------------------------
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)

data_dir = os.path.join(project_root, "data")
outputs_dir = os.path.join(project_root, "outputs")
os.makedirs(outputs_dir, exist_ok=True)

# ------------------------
# Step 1: Prepare transactions
# ------------------------
txn_csv = os.path.join(data_dir, "transactions.csv")  # Your small transaction file
credit_csv = os.path.join(data_dir, "creditcard.csv") # Kaggle dataset

# Load transactions & Kaggle dataset
txn = pd.read_csv(txn_csv)
credit = pd.read_csv(credit_csv)

feature_cols = ['Time'] + [f'V{i}' for i in range(1,29)] + ['Amount']
for col in feature_cols:
    # overwrite or create only once
    txn[col] = np.random.choice(credit[col], size=len(txn))

# OR, safer: drop duplicates immediately after
txn = txn.loc[:, ~txn.columns.duplicated()]

# Add alert column if missing
if 'alert' not in txn.columns:
    txn['alert'] = 0

# Save prepared transactions
txn_ready_path = os.path.join(outputs_dir, "transactions_ready.csv")
txn.to_csv(txn_ready_path, index=False)
print(f"✅ transactions_ready.csv saved at: {txn_ready_path}")

# ------------------------
# Step 2: Train ML model & predict fraud
# ------------------------
X = credit[feature_cols]
y = credit['Class']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier(n_estimators=50, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)
print("✅ ML model trained on Kaggle dataset")

# Predict on our transactions
txn['predicted_fraud'] = model.predict(txn[feature_cols])

# Save transactions with fraud predictions
txn_fraud_path = os.path.join(outputs_dir, "transactions_with_fraud.csv")
txn.to_csv(txn_fraud_path, index=False)
print(f"✅ transactions_with_fraud.csv saved at: {txn_fraud_path}")

# ------------------------
# Step 3: Flag predicted frauds
# ------------------------
frauds = txn[txn['predicted_fraud'] == 1]

fraud_alerts_path = os.path.join(outputs_dir, "fraud_alerts.csv")
frauds.to_csv(fraud_alerts_path, index=False)
print(f"✅ fraud_alerts.csv saved at: {fraud_alerts_path}")

# ------------------------
# Step 4: Generate fraud report (CSV + PDF)
# ------------------------
# CSV report
fraud_report_csv = os.path.join(outputs_dir, "fraud_alert_report.csv")
frauds.to_csv(fraud_report_csv, index=False)
print(f"✅ Fraud report CSV saved at: {fraud_report_csv}")

# PDF report
fraud_report_pdf = os.path.join(outputs_dir, "fraud_alert_report.pdf")
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)
pdf.cell(200, 10, txt="Fraud Alert Report", ln=1, align="C")

for i, row in frauds.iterrows():
    pdf.cell(0, 8, txt=f"Txn ID: {row['txn_id']} | Amount: {row['amount']} | Alert: {row['alert']} | Predicted Fraud: {row['predicted_fraud']}", ln=1)

pdf.output(fraud_report_pdf)
print(f"✅ Fraud report PDF saved at: {fraud_report_pdf}")

# ------------------------
# Step 5: Summary statistics
# ------------------------
print("\n--- Summary ---")
print("Total transactions:", len(txn))
print("Total predicted frauds:", txn['predicted_fraud'].sum())
print("High-risk alerts overlapping predicted frauds:", 
      txn[(txn['alert']==1) & (txn['predicted_fraud']==1)].shape[0])