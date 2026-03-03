import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

data = {
    'Length': [23.2, 24.0, 23.9, 26.3, 26.5, 26.8, 29.7, 34.5, 35.0, 39.0],
    'Weight': [242, 290, 340, 363, 430, 450, 500, 700, 720, 850]
}
df = pd.DataFrame(data)
df.to_csv('Fish_Dataset.csv', index=False)

X = df[['Length']].values
y = df['Weight'].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

regressor = LinearRegression()
regressor.fit(X_train, y_train)

y_pred = regressor.predict(X_test)

print('R2 Score:', r2_score(y_test, y_pred))

plt.scatter(X, y, color='blue')
plt.plot(X_train, regressor.predict(X_train), color='red')
plt.title('Fish Length vs Weight')
plt.xlabel('Length')
plt.ylabel('Weight')
plt.show()
