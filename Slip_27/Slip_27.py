import pandas as pd
from mlxtend.frequent_patterns import apriori
from mlxtend.preprocessing import TransactionEncoder

transactions = [
    ['Bat', 'Ball', 'Gloves'],
    ['Ball', 'Gloves'],
    ['Bat', 'Ball'],
    ['Bat', 'Helmet'],
    ['Ball', 'Gloves', 'Helmet']
]

te = TransactionEncoder()
df = pd.DataFrame(te.fit_transform(transactions), columns=te.columns_)
print(apriori(df, min_support=0.4, use_colnames=True))
