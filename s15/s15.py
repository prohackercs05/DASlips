import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder

data = [
    ['Tata', 'Nexon', '2017'],
    ['MG', 'Astor', '2021'],
    ['KIA', 'Seltos', '2019'],
    ['Hyundai', 'Creta', '2015']
]

te = TransactionEncoder()
df = pd.DataFrame(te.fit_transform(data), columns=te.columns_)

print("Apriori with Support 0.2:")
print(apriori(df, min_support=0.2, use_colnames=True))
