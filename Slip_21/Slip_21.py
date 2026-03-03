import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

data = {'Age': [20, 25, 30, 35, 40, 45, 50, 55],
        'Estimated Salary': [20000, 25000, 35000, 45000, 50000, 60000, 80000, 100000]}
df = pd.DataFrame(data)
df.to_csv('User_Data_LR.csv', index=False)

X = df[['Age']].values
y = df['Estimated Salary'].values
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

regressor = LinearRegression()
regressor.fit(X_train, y_train)
print("Salary for age 32:", regressor.predict([[32]]))
