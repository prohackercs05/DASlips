import pandas as pd
import os

file = 'INvideos.csv'
if not os.path.exists(file):
    pd.DataFrame({
        'publish_time': ['2017-11-14T17:14:03.000Z', '2017-11-15T15:24:10.000Z'],
        'views': [1000, 2000], 'likes': [50, 100], 'dislikes': [5, 10]
    }).to_csv(file, index=False)

df = pd.read_csv(file)
print("Info:")
print(df.info())

df['publish_time'] = pd.to_datetime(df['publish_time']).dt.date

print("\nSum of Stats:")
print(df[['views', 'likes', 'dislikes']].sum())
print("\nUpdated Date Columns:")
print(df.head())
