# scripts/analyze_frauds.py

import os
import pandas as pd
from fpdf import FPDF

# ------------------------
# Paths
# ------------------------
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
outputs_dir = os.path.join(project_root, "outputs")
os.makedirs(outputs_dir, exist_ok=True)

# ------------------------
# Step 1: Load ML predictions
# ------------------------
txn_path = os.path.join(outputs_dir, "transactions_with_fraud.csv")
txn = pd.read_csv(txn_path)

# ------------------------
# Step 2: Summary statistics
# ------------------------
total_frauds = txn['predicted_fraud'].sum()
high_risk_overlap = txn[(txn['alert']==1) & (txn['predicted_fraud']==1)].shape[0]

print("📊 Summary Statistics")
print("Total predicted frauds:", total_frauds)
print("High-risk alerts overlapping predicted frauds:", high_risk_overlap)

# ------------------------
# Step 3: Save flagged frauds CSV for pipeline
# ------------------------
frauds = txn[txn['predicted_fraud'] == 1]
fraud_alerts_path = os.path.join(outputs_dir, "fraud_alerts.csv")
frauds.to_csv(fraud_alerts_path, index=False)
print("✅ Flagged fraud transactions saved to:", fraud_alerts_path)

# ------------------------
# Step 4: Generate investigator-friendly CSV report
# ------------------------
fraud_report_csv = os.path.join(outputs_dir, "fraud_alert_report.csv")
frauds.to_csv(fraud_report_csv, index=False)
print("✅ Fraud alert report CSV saved at:", fraud_report_csv)

# ------------------------
# Step 5: Generate PDF report for investigators
# ------------------------
fraud_report_pdf = os.path.join(outputs_dir, "fraud_alert_report.pdf")

pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)
pdf.cell(200, 10, txt="Fraud Alert Report", ln=1, align="C")

for i, row in frauds.iterrows():
    pdf.cell(0, 8, txt=f"Txn ID: {row['txn_id']} | Amount: {row['amount']} | Alert: {row['alert']} | Predicted Fraud: {row['predicted_fraud']}", ln=1)

pdf.output(fraud_report_pdf)
print("✅ Fraud alert report PDF saved at:", fraud_report_pdf)