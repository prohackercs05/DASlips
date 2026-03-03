import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import os

data_path = 'iris.csv'
if not os.path.exists(data_path):
    from sklearn.datasets import load_iris
    iris = load_iris()
    df = pd.DataFrame(data= np.c_[iris['data'], iris['target']],
                     columns= iris['feature_names'] + ['target'])
    df['Species'] = df['target'].map({0: 'Iris-setosa', 1: 'Iris-versicolor', 2: 'Iris-virginica'})
    df.to_csv('iris.csv', index=False)
else:
    df = pd.read_csv(data_path)

print("Columns:", df.columns)
print(df.head())

print("\n--- Statistical Details by Species ---")
stats = df.groupby('Species').describe().T
print(stats)

X = df.iloc[:, 0:4].values
y = df['Species'].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression(max_iter=200)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print("\nAccuracy of the Model:", accuracy_score(y_test, y_pred))
