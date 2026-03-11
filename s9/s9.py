import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder

transactions = [
    ['Laptop', 'Mouse', 'Keyboard'],
    ['Mouse', 'Keyboard'],
    ['Laptop', 'Mouse'],
    ['Laptop', 'Monitor', 'Keyboard'],
    ['Keyboard', 'Monitor']
]

te = TransactionEncoder()
df = pd.DataFrame(te.fit_transform(transactions), columns=te.columns_)

freq_items = apriori(df, min_support=0.4, use_colnames=True)
rules = association_rules(freq_items, metric='confidence', min_threshold=0.6)
print(rules)
