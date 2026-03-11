import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

np.random.seed(0)
salaries = np.random.randint(30000, 150000, 50)
purchases = salaries * 0.05 + np.random.randint(100, 1000, 50) 

df = pd.DataFrame({'Salary': salaries, 'Purchases': purchases})
df.to_csv('Salary_Purchases.csv', index=False)
print("Dataset saved.")
print(df.head())

X = df[['Salary']].values
y = df['Purchases'].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("X_train:", X_train.flatten())
print("X_test:", X_test.flatten())

regressor = LinearRegression()
regressor.fit(X_train, y_train)

y_pred = regressor.predict(X_test)

print('R2 score:', r2_score(y_test, y_pred))

plt.scatter(X_test, y_test, color='green')
plt.plot(X_train, regressor.predict(X_train), color='red')
plt.title('Salary vs Purchases')
plt.show()
