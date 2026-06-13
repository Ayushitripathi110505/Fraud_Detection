# scripts/review_layer.py
import sqlite3
import pandas as pd
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
outputs_dir = os.path.join(project_root, "outputs")
db_path = os.path.join(outputs_dir, "fraud_alerts.db")

# Connect and load alerts
conn = sqlite3.connect(db_path)
alerts = pd.read_sql("SELECT * FROM alerts", conn)

# Example: mark suspicious accounts
alerts['review_status'] = 'pending'
alerts.loc[alerts['predicted_fraud'] == 1, 'review_status'] = 'suspicious'

# Update DB
alerts.to_sql("alerts", conn, if_exists="replace", index=False)
conn.close()
print("✅ Review layer applied; suspicious accounts marked.")