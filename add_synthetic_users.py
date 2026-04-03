import pandas as pd
from faker import Faker

# Initialize Faker
fake = Faker()

# Load your dataset
df = pd.read_csv("creditcard.csv")

# Option 1: Unique user per transaction
df['user_id'] = [fake.uuid4() for _ in range(len(df))]
df['user_name'] = [fake.name() for _ in range(len(df))]

# Option 2: Multiple transactions per user (more realistic)
# Create a pool of 50 users
user_pool = [(fake.uuid4(), fake.name()) for _ in range(50)]
df['user_id'] = [user_pool[i % 50][0] for i in range(len(df))]
df['user_name'] = [user_pool[i % 50][1] for i in range(len(df))]

# Preview
print(df.head())

# Save updated dataset
df.to_csv("creditcard_with_users.csv", index=False)