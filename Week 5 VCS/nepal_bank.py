import pandas as pd

df= pd.read_csv(r"D:\KINGS BSCS\Courses\PRG200\nepal_bank_transactions.csv")

first_five_rows = df.head()
last_five_rows = df.tail()

print("First five rows of the DataFrame:")
print(first_five_rows)
print("\nLast five rows of the DataFrame:")
print(last_five_rows)