import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

def remove_stopwords(text):
    sw = set(stopwords.words('english'))
    tokens = word_tokenize(text)
    return ' '.join([w for w in tokens if w.lower() not in sw])

text = "The quick brown fox jumps over the lazy dog near the river."
print("Cleaned Text:", remove_stopwords(text))
