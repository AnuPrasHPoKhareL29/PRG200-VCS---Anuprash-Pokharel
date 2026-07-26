import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv('bhatbhateni_sales.csv')
print("Before dropping duplicates:", df.shape)
df = df.drop_duplicates()
print("After dropping duplicates:", df.shape)  # (18088, 11)
cust_map = df.dropna(subset=['CustomerName']).groupby('CustomerID')['CustomerName'].first().to_dict()
df['CustomerName'] = df['CustomerName'].fillna(df['CustomerID'].map(cust_map))
prod_cat_map = df.dropna(subset=['ProductCategory']).groupby('ProductName')['ProductCategory'].first().to_dict()
df['ProductCategory'] = df['ProductCategory'].fillna(df['ProductName'].map(prod_cat_map))
df['UnitPrice'] = df['UnitPrice'].fillna(df['TotalAmount'] / df['Quantity'])
df['PaymentMethod'] = df['PaymentMethod'].fillna('Unknown')
print(df.isnull().sum())
df['Date'] = pd.to_datetime(df['Date'])
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['MonthName'] = df['Date'].dt.strftime('%b')
df['DayOfWeek'] = df['Date'].dt.day_name()
df['IsWeekend'] = df['Date'].dt.dayofweek.isin([5, 6])
df['City'] = df['Branch'].apply(lambda x: x.split(' - ')[0])
df['Location'] = df['Branch'].apply(lambda x: x.split(' - ')[1])
df['TotalAmount_Check'] = df['Quantity'] * df['UnitPrice']
assert np.isclose(df['TotalAmount'], df['TotalAmount_Check']).all()
df.drop(columns=['TotalAmount_Check'], inplace=True)
X = df[['Quantity', 'UnitPrice', 'Branch', 'ProductCategory']]
X = pd.get_dummies(X, columns=['Branch', 'ProductCategory'], drop_first=True)
y = df['TotalAmount']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
print(f"R^2 Score: {r2_score(y_test, y_pred):.4f}") # R^2 = 1.0000