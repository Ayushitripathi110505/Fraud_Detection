import pandas as pd
from faker import Faker

# Initialize Faker
fake = Faker()

# Load dataset
df = pd.read_csv("creditcard.csv")

# Add synthetic users (multiple transactions per user)
user_pool = [(fake.uuid4(), fake.name()) for _ in range(50)]
df['user_id'] = [user_pool[i % 50][0] for i in range(len(df))]
df['user_name'] = [user_pool[i % 50][1] for i in range(len(df))]

# Flag fraudulent transactions (Class == 1)
fraud_transactions = df[df['Class'] == 1]

# Generate alerts for all fraudulent transactions
for index, transaction in fraud_transactions.iterrows():
    alert_message = (
        f"Transaction of ${transaction['Amount']} on {transaction['Time']} "
        f"from user {transaction['user_name']} (ID: {transaction['user_id']}) "
        "flagged as high risk due to unusual location."
    )
    print(alert_message)