import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

data = {
    'Height': [150, 160, 165, 170, 175, 180, 185, 190],
    'Weight': [50, 60, 63, 68, 72, 80, 85, 92]
}
df = pd.DataFrame(data)
df.to_csv('heights_weights.csv', index=False)

X = df[['Height']].values
y = df['Weight'].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

regressor = LinearRegression()
regressor.fit(X_train, y_train)
print("Model trained.")

plt.scatter(X, y, color='blue')
plt.plot(X_train, regressor.predict(X_train), color='red')
plt.title('Height vs Weight')
plt.xlabel('Height')
plt.ylabel('Weight')
plt.show()
