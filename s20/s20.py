import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

text = "the best way to prepare for the academy awards is to watch as many of the nominated films as possible. You should also follow the latest news and predictions from industry experts and take note of the frontrunners in each category."

sw = set(stopwords.words('english'))
tokens = word_tokenize(text)
filtered = [w for w in tokens if w.lower() not in sw]

print("Original Length:", len(tokens))
print("Filtered Length:", len(filtered))
print("Result:", ' '.join(filtered))
