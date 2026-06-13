# scripts/sar_report.py
import pandas as pd
from fpdf import FPDF
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
outputs_dir = os.path.join(project_root, "outputs")
fraud_path = os.path.join(outputs_dir, "fraud_alerts.csv")

frauds = pd.read_csv(fraud_path)

# Generate TXT report
txt_path = os.path.join(outputs_dir, "sar_report.txt")
with open(txt_path, 'w') as f:
    for _, row in frauds.iterrows():
        f.write(f"Txn ID: {row['txn_id']}, Amount: {row['amount']}, Predicted Fraud: {row['predicted_fraud']}\n")
print(f"✅ SAR TXT report saved at: {txt_path}")

# Generate PDF report
pdf_path = os.path.join(outputs_dir, "sar_report.pdf")
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)
pdf.cell(200, 10, txt="SAR Report", ln=1, align="C")
for _, row in frauds.iterrows():
    pdf.cell(0, 8, txt=f"Txn ID: {row['txn_id']} | Amount: {row['amount']} | Predicted Fraud: {row['predicted_fraud']}", ln=1)
pdf.output(pdf_path)
print(f"✅ SAR PDF report saved at: {pdf_path}")