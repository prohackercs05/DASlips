import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
import heapq

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

text = "So, keep working. Keep striving. Never give up. Fall seven times, get up eight. Ease is a greater threat to progress than hardship. So, keep moving, keep growing, keep learning. See you at work."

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

print(extract_summary(text))
