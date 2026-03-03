import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize
import heapq

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

text = """Artificial intelligence (AI) is intelligence demonstrated by machines, as opposed to natural intelligence displayed by animals including humans. AI research has been defined as the field of study of intelligent agents, which are systems that perceive their environment and take actions that maximize their chance of successfully achieving their goals. AI was founded as an academic discipline in 1956, and in the years since has experienced several waves of optimism. The field of AI is broad and encompasses machine learning, deep learning, and neural networks."""

def summarize(text, n=2):
    stopwords_list = set(stopwords.words('english'))
    words = word_tokenize(text.lower())
    
    freq_table = {}
    for word in words:
        if word not in stopwords_list:
            freq_table[word] = freq_table.get(word, 0) + 1
            
    sentences = sent_tokenize(text)
    sent_scores = {}
    for sent in sentences:
        for word in word_tokenize(sent.lower()):
            if word in freq_table:
                sent_scores[sent] = sent_scores.get(sent, 0) + freq_table[word]
                
    summary_sentences = heapq.nlargest(n, sent_scores, key=sent_scores.get)
    return ' '.join(summary_sentences)

print("Summary:")
print(summarize(text))
