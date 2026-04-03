import pandas as pd

txn = pd.read_csv("../outputs/transactions_with_alert.csv")
print(txn.columns)