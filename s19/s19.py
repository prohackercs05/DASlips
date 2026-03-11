import pandas as pd
from textblob import TextBlob
import os

file = 'movie_review.csv'
if not os.path.exists(file):
    pd.DataFrame({'text': ['I loved it!', 'It was terrible', 'A mediocre movie']}).to_csv(file, index=False)

df = pd.read_csv(file)
df['sentiment'] = df['text'].apply(lambda tx: TextBlob(str(tx)).sentiment.polarity)

df['label'] = df['sentiment'].apply(lambda s: 'Positive' if s > 0 else ('Negative' if s < 0 else 'Neutral'))
print(df.head())
