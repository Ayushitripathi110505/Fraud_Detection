from faker import Faker
import pandas as pd
import random

fake = Faker()

df = pd.read_csv("creditcard.csv")

# Create IDs
df['user_id'] = df.index
df['card_id'] = df.index
df['txn_id'] = df.index

# USERS
users = []
for uid in df['user_id']:
    users.append({
        "user_id": uid,
        "name": fake.name(),
        "email": fake.email(),
        "city": fake.city(),
        "age": random.randint(18, 70)
    })

pd.DataFrame(users).to_csv("users.csv", index=False)

# CARDS
cards = df[['card_id']].drop_duplicates()
cards['card_type'] = "credit"
cards.to_csv("cards.csv", index=False)

# TRANSACTIONS
transactions = df[['txn_id','Amount','Time','Class']]
transactions.columns = ['txn_id','amount','time','is_fraud']
transactions.to_csv("transactions.csv", index=False)

# EDGES
df[['user_id','card_id']].to_csv("user_card.csv", index=False)
df[['card_id','txn_id']].to_csv("card_txn.csv", index=False)
df[['user_id','txn_id']].to_csv("user_txn.csv", index=False)

print("✅ All CSV files created")