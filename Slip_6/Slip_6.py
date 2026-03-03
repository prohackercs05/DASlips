import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder

transactions = [
    ['Bread', 'Milk'],
    ['Bread', 'Diaper', 'Beer', 'Eggs'],
    ['Milk', 'Diaper', 'Beer', 'Coke'],
    ['Bread', 'Milk', 'Diaper', 'Beer'],
    ['Bread', 'Milk', 'Diaper', 'Coke']
]

te = TransactionEncoder()
te_array = te.fit(transactions).transform(transactions)
df = pd.DataFrame(te_array, columns=te.columns_)

print("One-Hot Encoded DataFrame:")
print(df)

sup_values = [0.2, 0.4, 0.6]

for sup in sup_values:
    print(f"\n--- Apriori with min_support = {sup} ---")
    freq_items = apriori(df, min_support=sup, use_colnames=True)
    print("Frequent Itemsets:")
    print(freq_items)
    
    if not freq_items.empty:
        rules = association_rules(freq_items, metric='confidence', min_threshold=0.5)
        print("Association Rules:")
        print(rules[['antecedents', 'consequents', 'support', 'confidence']])
