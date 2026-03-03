import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn import metrics
import seaborn as sn
import matplotlib.pyplot as plt

np.random.seed(1)
rows = 100
data = {
    'User ID': np.arange(1, rows + 1),
    'Gender': np.random.choice(['Male', 'Female'], rows),
    'Age': np.random.randint(18, 60, rows),
    'Estimated Salary': np.random.randint(15000, 150000, rows)
}
df = pd.DataFrame(data)
df['Purchased'] = ((df['Age'] > 40) | (df['Estimated Salary'] > 100000)).astype(int)
df.to_csv('User_Data.csv', index=False)
print(df.head())

df['Gender'] = df['Gender'].map({'Male': 1, 'Female': 0})

X = df[['Age', 'Estimated Salary']].values
y = df['Purchased'].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0)

model = LogisticRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

cm = pd.crosstab(y_test, y_pred, rownames=['Actual'], colnames=['Predicted'])
sn.heatmap(cm, annot=True)
print('Accuracy:', metrics.accuracy_score(y_test, y_pred))
plt.show()
