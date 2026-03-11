import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
import heapq

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

text = "the best way to prepare for the academy awards is to watch as many of the nominated films as possible. You should also follow the latest news and predictions from industry experts and take note of the frontrunners in each category."

def extract_summary(txt, n=1):
    sw = set(stopwords.words('english'))
    words = word_tokenize(txt.lower())
    freq = {}
    for w in words:
        if w not in sw and w.isalnum(): freq[w] = freq.get(w, 0) + 1
    
    sents = sent_tokenize(txt)
    scores = {}
    for s in sents:
        for w in word_tokenize(s.lower()):
            if w in freq: scores[s] = scores.get(s, 0) + freq[w]
            
    return ' '.join(heapq.nlargest(n, scores, key=scores.get))

print("Final Summary:")
print(extract_summary(text))
