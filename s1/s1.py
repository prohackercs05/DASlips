import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_squared_error

data = {
    'Level': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Salary': [45000, 50000, 60000, 80000, 110000, 150000, 200000, 300000, 500000, 1000000]
}
df = pd.DataFrame(data)
df.to_csv('Position_Salaries.csv', index=False)
print("Dataset created and saved as Position_Salaries.csv")
print(df.head())

X = df[['Level']].values
y = df['Salary'].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

print("Training Set (70%):")
print(X_train)
print("Testing Set (30%):")
print(X_test)

regressor = LinearRegression()
regressor.fit(X_train, y_train)

y_pred = regressor.predict(X_test)

print('R2 score: %.2f' % r2_score(y_test, y_pred))
print('Mean Error:', mean_squared_error(y_test, y_pred))

plt.scatter(X, y, color="red")
plt.plot(X_train, regressor.predict(X_train), color="blue")
plt.title('Level vs Salary (Linear Regression)')
plt.xlabel('Level')
plt.ylabel('Salary')
plt.show()
