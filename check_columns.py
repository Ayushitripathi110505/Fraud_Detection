import pandas as pd
df = pd.read_csv("outputs/transactions_with_fraud.csv")
print(df.head())
print(df.info())
print(df['predicted_fraud'].value_counts())