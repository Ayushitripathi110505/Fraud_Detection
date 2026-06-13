# scripts/save_alerts_db.py

import sqlite3
import pandas as pd
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
outputs_dir = os.path.join(project_root, "outputs")
fraud_csv_path = os.path.join(outputs_dir, "fraud_alerts.csv")
db_path = os.path.join(outputs_dir, "fraud_alerts.db")

# 1. Load fraud alerts
frauds = pd.read_csv(fraud_csv_path)

# 2. Normalize column names (Strip spaces AND convert to lowercase)
# This ensures "Time" and "time" are treated as the same column
frauds.columns = [col.strip().lower() for col in frauds.columns]

# 3. Remove duplicate columns 
# Now that names are normalized, this will actually catch "Time" vs "time"
frauds = frauds.loc[:, ~frauds.columns.duplicated()]

# 4. Save to SQLite
conn = sqlite3.connect(db_path)
try:
    frauds.to_sql("alerts", conn, if_exists="replace", index=False)
    print(f"✅ Fraud alerts saved in database at: {db_path}")
except Exception as e:
    print(f"❌ Failed to save to database: {e}")
finally:
    conn.close()