import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

data = {'HP': [100, 150, 200, 250, 300, 350, 400],
        'MSRP': [20000, 28000, 35000, 45000, 55000, 68000, 80000]}
df = pd.DataFrame(data)

X = df[['HP']].values
y = df['MSRP'].values

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression().fit(X_train, y_train)
print("Coefficient:", model.coef_)
print("Score:", model.score(X_test, y_test))
