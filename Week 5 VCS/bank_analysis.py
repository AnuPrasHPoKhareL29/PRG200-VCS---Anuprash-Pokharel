import pandas as pd

df= pd.read_csv(r"D:\KINGS BSCS\Courses\PRG200\nepal_bank_transactions.csv")

first_five_rows = df.head()
last_five_rows = df.tail()

print(f"Features :\n{df.columns}")
print("First five rows of the DataFrame:")
print(first_five_rows)
print("\nLast five rows of the DataFrame:")
print(last_five_rows)
print(f"Row count: {df.shape[0]}, Column count: {df.shape[1]}")
print(f"DataFrame Info:")
print(df.info())
print(f"DataFrame Description:")
print(df.describe())
print(f"channel:\n{df['channel'].head()}")
print(f"channel and amount:\n{df[['channel', 'amount_npr']].head()}")