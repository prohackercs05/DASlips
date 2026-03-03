ASSIGNMENT 1: Linear and logistics regression

🔹 Linear Regression (Car Dataset)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score,mean_squared_error
%matplotlib inline

---

🔹 Linear Regression Example (Simple sklearn demo)

from sklearn import linear_model

---

🔹 Logistic Regression (Student Admission Dataset)

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn import metrics
import seaborn as sn
import matplotlib.pyplot as plt

---

✅ DEMO PROGRAMS

---

🔹 DEMO 1: Linear Regression Model (Car Dataset)

df = pd.read_csv('C:/TYBSC/car_data.csv') # Importing the data set
df.sample(5) #previewing dataset randomly

print(df.shape) # view the dataset shape
print(df['Make'].value_counts()) # viewing Car companies with their cars number

new_df = df[df['Make']=='Volkswagen'] # in this new data set we only take 'Volkswagen' Cars
print(new_df.shape) # Viewing the new dataset shape
print(new_df.isnull().sum()) # Is there any Null or Empty cell presents
new_df = new_df.dropna() # Deleting the rows which have Empty cells
new_df.shape # After deletion Viewing the shape
new_df.isnull().sum() #Is there any Null or Empty cell presents
new_df.sample(2) # Checking the random dataset sample

new_df = new_df[['Engine HP','MSRP']] # We only take the 'Engine HP' and 'MSRP' columns
new_df.sample(5) # Checking the random dataset sample

X = np.array(new_df[['Engine HP']]) # Storing into X the 'Engine HP' as np.array
y = np.array(new_df[['MSRP']]) # Storing into y the 'MSRP' as np.array

print(X.shape) # Viewing the shape of X
print(y.shape) # Viewing the shape of y

Visualization

plt.scatter(X,y,color="red") # Plot a graph X vs y
plt.title('HP vs MSRP')
plt.xlabel('HP')
plt.ylabel('MSRP')
plt.show()

Train Test Split

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size = 0.25,random_state=15)

Create Model

regressor = LinearRegression() # Creating a regressor
regressor.fit(X_train,y_train) # Fiting the dataset into the model

Residual Analysis

plt.scatter(X_test,y_test,color="green") # Plot a graph with X_test vs y_test
plt.plot(X_train,regressor.predict(X_train),color="red",linewidth=3) # Regressor line showing
plt.title('Regression(Test Set)')
plt.xlabel('HP')
plt.ylabel('MSRP')
plt.show()

plt.scatter(X_train,y_train,color="blue") # Plot a graph with X_train vs y_train
plt.plot(X_train,regressor.predict(X_train),color="red",linewidth=3) # Regressor line showing
plt.title('Regression(training Set)')
plt.xlabel('HP')
plt.ylabel('MSRP')
plt.show()

Predictions & Metrics

y_pred = regressor.predict(X_test)

print('R2 score: %.2f' % r2_score(y_test,y_pred)) # Printing R2 Score
print('Mean Error :',mean_squared_error(y_test,y_pred)) # Printing the mean error

def car_price(hp): # A function to predict the price according to Horse power
result = regressor.predict(np.array(hp).reshape(1, -1))
return(result[0,0])

car_hp = int(input('Enter Volkswagen cars Horse Power : '))
print('This Volkswagen Price will be : ',int(car_price(car_hp)\*69,'₹'))

---

🔹 DEMO 2: Simple Linear Regression Example (sklearn basic)

features = [[2],[1],[5],[10]]
labels = [27, 11, 75, 155]

clf = linear_model.LinearRegression()
clf=clf.fit(features,labels)

predicted = clf.predict([[8]])
print(predicted)

---

🔹 DEMO 3: Logistic Regression Model (Student Admission Dataset)

data = pd.read_csv("C:\TYBSC\Student_Score.csv") # dataset

Splitting Data

x = dataset.iloc[:, [2,3]].values
y = dataset.iloc[:, 4].values

x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.25,random_state=0)

Create Model

logistic_regression= LogisticRegression()
logistic_regression.fit(x_train,y_train)

y_pred=logistic_regression.predict(x_test)

Confusion Matrix & Accuracy

confusion_matrix = pd.crosstab(y_test, y_pred, rownames=['Actual'], colnames=['Predicted'])
sn.heatmap(confusion_matrix, annot=True)

print('Accuracy: ',metrics.accuracy_score(y_test, y_pred))
plt.show()

Print Test Data and Predictions

print (x_test)
print (y_pred)

---

Assignment 2 : Frequent itemset and association mining rules

✅ Step 1: Install the libraries

pip install mlxtend

---

✅ Step 2: Import the libraries

import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

---

✅ Step 3: Read the data, encode the data

Create the sample dataset

transactions = [['eggs', 'milk','bread'],
                ['eggs', 'apple'],
                ['milk', 'bread'],
                ['apple', 'milk'],
                ['milk', 'apple', 'bread']]

---

Convert text data into numeric format using TransactionEncoder

from mlxtend.preprocessing import TransactionEncoder
te = TransactionEncoder()
te*array = te.fit(transactions).transform(transactions)
df = pd.DataFrame(te_array, columns=te.columns*)
df

---

✅ Step 4: Find the frequent itemsets

Generate frequent itemsets that have a support value of at least 50%.

freq_items = apriori(df, min_support = 0.5, use_colnames = True)
print(freq_items)

Change the value of the min_support and see the output.

---

✅ Step 5: Generate the association rules

Generate association rules that have a support value of at least 5%

rules = association_rules(freq_items, metric ='support', min_threshold=0.05)

rules = rules.sort_values(['support', 'confidence'], ascending =[False,False])

print(rules)

---

✅ For Standard Dataset (CSV File)

1. Download the csv file

from google.colab import files
data = files.upload()

---

2. Read the data from the csv file

import io
import pandas as pd

df = pd.read_csv(io.BytesIO(data['Market_Basket_Optimisation.csv']))

---

3. Convert Pandas DataFrame into a list of lists for encoding

transactions = []
for i in range(0, len(df)):
transactions.append([str(df.values[i,j]) for j in range(0, len(df.columns))])

---

4. Apply TransformEncoder to the transactions list

from mlxtend.preprocessing import TransactionEncoder

te = TransactionEncoder()
te*array = te.fit(transactions).transform(transactions)
df = pd.DataFrame(te_array, columns=te.columns*)

---

5. Apply the apriori algorithm

freq_items = apriori(df, min_support=0.01, use_colnames=True)

rules = association_rules(freq_items, metric='confidence', min_threshold=0.5)

rules = rules.sort_values(['support', 'confidence'], ascending=[False, False])

print(rules)

---

## Assignment 3 : Text and Social Media Analytics

📌 MODULE / LIBRARY INSTALLATION PROCESS

🔹 Install NLTK

pip install nltk

Download NLTK Packages

import nltk
nltk.download()

OR download all packages:

nltk.download('all')

Download specific package:

nltk.download('package_name')

Example:

nltk.download('punkt')

---

🔹 Download Stopwords

import nltk
nltk.download('stopwords')

---

🔹 Download WordNet (for Lemmatization)

import nltk
nltk.download('wordnet')

---

🔹 Download POS Tagger

import nltk
nltk.download('averaged_perceptron_tagger')

---

🔹 Download VADER Lexicon

import nltk
nltk.download('vader_lexicon')

---

🔹 Install WordCloud

pip install wordcloud

---

🔹 Install Tweepy (Twitter API)

pip install tweepy

---

📌 DEMO PROGRAMS

---

🔹 Tokenization Example

from nltk.tokenize import sent_tokenize
from nltk.tokenize import word_tokenize

paragraph_text="""Hello all, Welcome to Python Programming Academy. Python Programming Academy is a nice platform to learn new programming skills. It is difficult to get enrolled in this Academy."""

tokenized_text_data=sent_tokenize(paragraph_text)
tokenized_words=word_tokenize(paragraph_text)

print("Tokenized Sentences : \n", tokenized_text_data, "\n")
print("Tokenized Words : \n",tokenized_words,"\n")

---

🔹 Frequency Distribution Example

from nltk.tokenize import word_tokenize
from nltk.probability import FreqDist

paragraph_text="""Hello all, Welcome to Python Programming Academy. Python Programming Academy is a nice platform to learn new programming skills. It is difficult to get enrolled in this Academy."""

tokenized_words=word_tokenize(paragraph_text)
frequency_distribution=FreqDist(tokenized_words)

print(frequency_distribution)
print(frequency_distribution.most_common(2))

import matplotlib.pyplot as plt
frequency_distribution.plot(32,cumulative=False)
plt.show()

---

🔹 Stopwords Removal Example

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

paragraph_text="""Hello all, Welcome to Python Programming Academy. Python Programming Academy is a nice platform to learn new programming skills. It is difficult to get enrolled in this Academy."""

tokenized_words=word_tokenize(paragraph_text)
stop_words_data=set(stopwords.words("english"))

filtered_words_list=[]
for words in tokenized_words:
if words not in stop_words_data:
filtered_words_list.append(words)

print("Tokenized Words : \n",tokenized_words,"\n")
print("Filtered Words : \n",filtered_words_list,"\n")

---

🔹 Stemming Example

from nltk.stem import PorterStemmer

porter_stemmer=PorterStemmer()
stemmed_text_words=[]

for words in filtered_words_list:
stemmed_text_words.append(porter_stemmer.stem(words))

print("Filtered Words : \n",tokenized_words,"\n")
print("Stemmed Words : \n",stemmed_text_words,"\n")

---

🔹 Lemmatization Example

from nltk.stem.wordnet import WordNetLemmatizer

lemmatizer=WordNetLemmatizer()
word_text="running"

print("Lemmatized Word : ",lemmatizer.lemmatize(word_text,"v"))

---

🔹 POS Tagging Example

from nltk.tokenize import word_tokenize
import nltk

text_data="Hello all, Welcome to Python programming"
tokenized_data=word_tokenize(text_data)

print(nltk.pos_tag(tokenized_data))

---

🔹 Text Summarization (Extractive) Sample Code

import nltk
nltk.download('all')
import re

text="""
Large paragraph of text
"""

text = re.sub(r'[[0-9]\*]', ' ', text)
text = re.sub(r'\s+', ' ', text)

text = re.sub(r'[[0-9]{\*]', ' ', text)
formatted_text = re.sub('[^a-zA-Z]', ' ', text)

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize

stopWords = set(stopwords.words("english"))
words = word_tokenize(formatted_text)

wordfreq = {}
for word in words:
if word in stopWords:
continue
if word in wordfreq:
wordfreq[word] += 1
else:
wordfreq[word] = 1

maximum_frequency = max(wordfreq.values())

for word in wordfreq.keys():
wordfreq[word] = (wordfreq[word]/maximum_frequency)

sentences = sent_tokenize(text)
sentenceValue = {}

for sentence in sentences:
for word, freq in wordfreq.items():
if word in sentence.lower():
if sentence in sentenceValue:
sentenceValue[sentence] += freq
else:
sentenceValue[sentence] = freq

import heapq
summary = ''
summary_sentences = heapq.nlargest(4, sentenceValue, key=sentenceValue.get)
summary = ' '.join(summary_sentences)
print(summary)

---

🔹 Sentiment Analysis (VADER)

Example 1

from nltk.sentiment.vader import SentimentIntensityAnalyzer

vader_analyzer=SentimentIntensityAnalyzer()
text1="I am feeling good"

print(vader_analyzer.polarity_scores(text1))

Example 2

text1="I hate tea"
print(vader_analyzer.polarity_scores(text1))

Example 3 (Overall Rating)

text1="I like Python"
result1=vader_analyzer.polarity_scores(text1)

print("The sentence is rated as ",result1['pos']*100,"% Positive")
print("The sentence is rated as ",result1['neg']*100,"% Negative")
print("The sentence is rated as ",result1['neu']\*100,"% Neutral")

if result1['compound']>=0.05:
print("Overall rating for sentence is Positive")
elif result1['compound']<=-0.05:
print("Overall rating for sentence is Negative")
else:
print("Overall rating for sentence is neutral")

---

📌 Install TextBlob

pip install textblob

---

📌 Import Required Libraries (Twitter Sentiment Analysis)

import tweepy
import pandas as pd
import matplotlib.pyplot as plt
import textblob
from nltk.sentiment.vader import SentimentIntensityAnalyzer

---

📌 Twitter API Authentication

# Twitter API Authentication.

auth=tweepy.OAuth2BearerHandler("Your Bearer Token")
api=tweepy.API(auth)

---

📌 Sentiment Analysis on Twitter Data

# Sentiment Analysis

def sentiment_percentage(tweet_emotion_part,num_tweets):
return 100\*float(tweet_emotion_part)/float(num_tweets)

# Get the tweets on the basis of Hash Tags or Keywords.

search_tag=input("Enter the Hash Tag or Keyword for which you want to get the tweets : ")
no_of_tweets=int(input("How many tweets you want ? "))

# Iterate over the tweets.

tweets=tweepy.Cursor(api.search_tweets, q=search_tag).items(no_of_tweets)

positive_tweets=0
negative_tweets=0
neutral_tweets=0
polarity_of_tweets=0

# Lists to store positive, negative and neutral tweets.

tweets_list=[]
positive_tweets_list=[]
negative_tweets_list=[]
neutral_tweets_list=[]

for tweet in tweets:
tweets_list.append(tweet.text)
analysis=textblob.TextBlob(tweet.text)
polarity_score=SentimentIntensityAnalyzer().polarity_scores(tweet.text)
negative_score=polarity_score['neg']
positive_score=polarity_score['pos']
neutral_score=polarity_score['neu']
compound_score=polarity_score['compound']

    polarity_of_tweets+=analysis.sentiment.polarity

    if negative_score>positive_score:
        negative_tweets_list.append(tweet.text)
        negative_tweets+=1
    elif positive_score>negative_score:
        positive_tweets_list.append(tweet.text)
        positive_tweets+=1
    elif positive_score==negative_score:
        neutral_tweets_list.append(tweet.text)
        neutral_tweets+=1

positive_tweets=sentiment_percentage(positive_tweets,no_of_tweets)
negative_tweets=sentiment_percentage(negative_tweets,no_of_tweets)
neutral_tweets=sentiment_percentage(neutral_tweets,no_of_tweets)
polarity_of_tweets=sentiment_percentage(polarity_of_tweets,no_of_tweets)

positive_tweets=format(positive_tweets,'.1f')
negative_tweets=format(negative_tweets,'.1f')
neutral_tweets=format(neutral_tweets,'.1f')

# Printing Positive, Negative and Neutral Tweets.

print("Positive Tweets : ")
print(positive_tweets_list)

print("Negative Tweees : ")
print(negative_tweets_list)

print("Neutral Tweets : ")
print(neutral_tweets_list)

# Plotting the data of Sentiment Analysis

labels=['Positive ['+str(positive_tweets)+'%]',
'Negative ['+str(negative_tweets)+'%]',
'Neutral ['+str(neutral_tweets)+'%]']

size=[positive_tweets,negative_tweets,neutral_tweets]
section_colors=['green','red','blue']

path,text=plt.pie(size,colors=section_colors,startangle=90)
plt.style.use('default')
plt.legend(labels)
plt.title("Sentiment Analysis on Twitter Data for "+search_tag)
plt.show()

---

📌 Getting Tweet Details (Likes & Retweets)

for tweet_info in tweets:
print("Tweet ID : ",tweet_info.id)
print("Created at : ",tweet_info.created_at)
print("Tweet : ",tweet_info.full_text)
print("Retweet count : ",tweet_info.retweet_count)
print("Favorite count : ",tweet_info.favorite_count)
print("\n")

# To find total number of tweets, likes and retweets on all tweets.

print("Total number of tweets : ",no_of_tweets)
print("Total number of likes on each tweet : ",
twitter_dataframe['favorite_count'].sum())
print("Total number of retweets on each tweet : ",
twitter_dataframe['retweet_count'].sum())

# To find the number of likes for the most liked tweet.

max_liked_tweet=twitter_dataframe['favorite_count'].max()
print("Number of likes for most liked tweet : ",max_liked_tweet)

# To find the number of retweets for the most retweeted tweet.

max_retweeted_tweet=twitter_dataframe['retweet_count'].max()
print("Number of retweets for the most retweeted tweet : ",max_retweeted_tweet)

# Most liked tweet text.

most_liked_tweet=twitter_dataframe[
twitter_dataframe['favorite_count']==twitter_dataframe['favorite_count'].max()
]
print("Most Liked Tweet : ")
print(most_liked_tweet['full_text'])

# Most retweeted tweet text.

most_retweeted_tweet=twitter_dataframe[
twitter_dataframe['retweet_count']==twitter_dataframe['retweet_count'].max()
]
print("Most Retweeted Tweet : ")
print(most_retweeted_tweet['full_text'])

---

📌 Facebook Data Using Graph API (Requests Method)

Import Libraries

import requests
import time
import pickle
import random

---

Provide Access Token and Graph URL

# Access Token

access_token="Your Access Token"

# In Graph URL, provide the correct version of Graph API.

graphURL="https://graph.facebook.com/v13.0/"

# Request URL to get the relevant data of Facebook Page Sanganak Academy.

requestURL="SanganakAcademy?fields=id,name,posts{message,created_time,comments.limit(0).summary(true),likes.limit(0).summary(true)}"

actual_url=graphURL+requestURL

---

Call Graph API

result=requests.get(actual_url,{'access_token':access_token})

---

Getting Posts from a Facebook Page

# To get all posts.

result=result.json()['posts']
print(result['data'])

# To get individual post

print(result['data'][0])

---

📌 Creating Facebook Post (facebook-sdk)

Install facebook-sdk

pip install facebook-sdk

---

Create Post

import facebook

access_token="Your Page Access Token"

fb=facebook.GraphAPI(access_token)

fb.put_object(parent_object='me',
connection_name='feed',
message='Hello all...Welcome to Sanganak Academy')

---

📌 Commenting on a Facebook Post

Method 1

fb.put_object(parent_object='12345_511268930590718',
connection_name='comments',
message='Nice Page...')

---

Method 2

fb.put_comment(object_id='12345_511268930590718',
message='Very Informative')

---

📌 Liking a Facebook Post

fb.put_like(object_id='12345_511268930590718')

---

📌 Deleting a Facebook Post

fb.delete_object(id='12345_511268930590718')

---

📌 Get Friends of Active User

friends = fb.get_connections(id='me', connection_name='friends')

---

📌 YouTube Data Analysis

Read Dataset

import pandas as pd
youtube_data=pd.read_csv('CAvideos.csv')

# Get the columns in a dataset

print(youtube_data.columns)

---

Total Views, Likes, Dislikes and Comments

print(youtube_data[['views','likes','dislikes','comment_count']].sum())

---

Top 5 Most Viewed Videos

print(youtube_data.sort_values(by='views',ascending=False).head(5))

---

Least Viewed Videos

print(youtube_data.sort_values(by='views',ascending=True).head(5))

---

Top 5 Most Liked Videos

print(youtube_data.sort_values(by='likes',ascending=False).head(5))

---

Least Liked Videos

print(youtube_data.sort_values(by='likes',ascending=True).head(5))

---

Year-wise Processing (Date Cleaning)

import datetime

i=0

for i in range(youtube_data.shape[0]):
date_time_obj = datetime.datetime.strptime(
youtube_data['publish_time'].at[i],
'%Y-%m-%dT%H:%M:%S.000Z'
)
youtube_data['publish_time'].at[i] = date_time_obj
i = i+1

date=[]
year=[]
month=[]
day=[]

for i in range(youtube_data.shape[0]):
d = youtube_data['publish_time'][i].date()
y = youtube_data['publish_time'][i].date().year
m = youtube_data['publish_time'][i].date().month
days = youtube_data['publish_time'][i].date().day

    date.append(d)
    year.append(y)
    month.append(m)
    day.append(d)

youtube_data.drop(['publish_time'], inplace=True,axis=1)
youtube_data['publish_time']=date
youtube_data['year']=year
youtube_data['month']=month
youtube_data['day']=day

---

Year-wise Statistics of Views

plt.scatter(youtube_data['year'], youtube_data['views'], c="red")
plt.xlabel("Year")
plt.ylabel("Views")
plt.show()

---

Year-wise Statistics of Likes

plt.scatter(youtube_data['year'], youtube_data['likes'], c="magenta")
plt.xlabel("Year")
plt.ylabel("Likes")
plt.show()

---

Year-wise Statistics of Dislikes

plt.scatter(youtube_data['year'], youtube_data['dislikes'], c="red")
plt.xlabel("Year")
plt.ylabel("Dislikes")
plt.show()

---

Viewers Who Reacted on Videos

import seaborn as sns
import matplotlib
import matplotlib.pyplot as plt

sns.set_style('darkgrid')
matplotlib.rcParams['font.size'] = 14
matplotlib.rcParams['figure.figsize'] = (12, 5)
matplotlib.rcParams['figure.facecolor'] = '#00000000'

fig = plt.figure()

axis1 = fig.add_axes([0, 0, 0.75, 0.75], aspect=1)

pie_vars = ['Reacters','Neutral']
pie_values = [
youtube_data['likes'].sum()+youtube_data['dislikes'].sum(),
youtube_data['views'].sum()-(youtube_data['likes'].sum()+youtube_data['dislikes'].sum())
]

axis1.pie(pie_values,labels=pie_vars,autopct='%1.2f%%')
axis1.set_title("Viewers who reacted on videos")

---

Types of Reactors

axis2 = fig.add_axes([0.8, 0, 0.75, 0.75], aspect=1)

pie_vars = ['Likers','Dislikers','Commenters']
pie_values = [
youtube_data['likes'].sum(),
youtube_data['dislikes'].sum(),
youtube_data['comment_count'].sum()
]

axis2.pie(pie_values,labels=pie_vars,autopct='%1.2f%%')
axis2.set_title("Types of reactors")

plt.show()

---
