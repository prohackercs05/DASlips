import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder
import os

file_name = 'groceries.csv'
if not os.path.exists(file_name):
    transactions = [['milk', 'bread'], ['eggs', 'milk', 'bread'], ['butter'], ['milk', 'butter']]
    pd.DataFrame(transactions).to_csv(file_name, index=False, header=None)
    
df_raw = pd.read_csv(file_name, header=None)
print(df_raw.head())

transactions = []
for i in range(len(df_raw)):
    transactions.append([str(df_raw.values[i, j]) for j in range(len(df_raw.columns)) if str(df_raw.values[i, j]) != 'nan'])

te = TransactionEncoder()
encoded_data = te.fit_transform(transactions)
df = pd.DataFrame(encoded_data, columns=te.columns_)

freq_items = apriori(df, min_support=0.1, use_colnames=True)
rules = association_rules(freq_items, metric='lift', min_threshold=1.0)
print(rules.sort_values('confidence', ascending=False))
