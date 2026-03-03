import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder
import os

file_path = 'Market_Basket_Optimisation.csv'
if not os.path.exists(file_path):
    dummy_data = [
        ['shrimp', 'almonds', 'eggs'],
        ['burger', 'meatballs', 'eggs'],
        ['muffins', 'milk'],
        ['shrimp', 'milk', 'eggs'],
        ['shrimp', 'pasta']
    ]
    df_raw = pd.DataFrame(dummy_data)
    df_raw.to_csv(file_path, index=False, header=None)
else:
    df_raw = pd.read_csv(file_path, header=None)

print("Dataset Info:")
print(df_raw.info())
print(df_raw.head())

df_raw.dropna(how='all', inplace=True)

transactions = []
for i in range(len(df_raw)):
    transactions.append([str(df_raw.values[i, j]) for j in range(len(df_raw.columns)) if str(df_raw.values[i, j]) != 'nan'])

te = TransactionEncoder()
te_array = te.fit(transactions).transform(transactions)
df = pd.DataFrame(te_array, columns=te.columns_)

print("Frequency of Items (Top 5):")
print(df.sum().sort_values(ascending=False).head())

freq_items = apriori(df, min_support=0.01, use_colnames=True)
rules = association_rules(freq_items, metric='confidence', min_threshold=0.2)

print("Frequent Itemsets found:", len(freq_items))
print(rules.head())
