import pandas as pd

age = pd.Series([22, 35, 58], name = "Age")
max_age = age.max()
min_age = age.min()
avg_age = age.mean()
print(age)
print(f"Maximum age: {max_age}")
print(f"Minimum age: {min_age}")
print(f"Average age: {avg_age}")