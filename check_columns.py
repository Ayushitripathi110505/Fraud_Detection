import pandas as pd

txn = pd.read_csv("../outputs/transactions_final.csv")
print(txn.head())
print(txn['predicted_fraud'].value_counts())