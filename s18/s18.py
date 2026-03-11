from wordcloud import WordCloud
import matplotlib.pyplot as plt
import nltk
from nltk.probability import FreqDist
from nltk.tokenize import word_tokenize

nltk.download('punkt')
nltk.download('punkt_tab')

text = "Life is what happens when you're busy making other plans. Plan your work and work your plan. Work hard and be kind."

tokens = word_tokenize(text.lower())
fdist = FreqDist(tokens)
print("Top 5 frequencies:", fdist.most_common(5))

wc = WordCloud(width=800, height=400, background_color='white').generate(text)
plt.imshow(wc)
plt.axis('off')
plt.show()
