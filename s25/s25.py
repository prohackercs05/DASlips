import pandas as pd
from textblob import TextBlob
import nltk
from nltk.tokenize import word_tokenize
import os

nltk.download('punkt')
nltk.download('punkt_tab')

file = 'covid_2021_1.csv'
if not os.path.exists(file):
    pd.DataFrame({'comment': ['Stay safe everyone!', 'Vaccine is important', 'Covid is bad']}).to_csv(file, index=False)

df = pd.read_csv(file)
print(df.info())

def analyze(txt):
    tokens = word_tokenize(str(txt))
    sentiment = TextBlob(str(txt)).sentiment.polarity
    return tokens, sentiment

df[['tokens', 'polarity']] = df['comment'].apply(lambda x: pd.Series(analyze(x)))
print(df.head())
