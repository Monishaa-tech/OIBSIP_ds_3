import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle

# 🔥 STRONG DATASET
data = {
    "text": [
        "Win money now",
        "Free iPhone offer",
        "Click here to claim prize",
        "You have won a lottery",
        "Congratulations you won cash",
        "Claim your reward now",
        "Urgent offer click here",

        "Hello friend",
        "Meeting tomorrow",
        "Project discussion today",
        "Let's catch up",
        "Dinner tonight",
        "Are you available?",
        "See you soon"
    ],
    "label": [
        1,1,1,1,1,1,1,
        0,0,0,0,0,0,0
    ]
}

df = pd.DataFrame(data)

vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform(df['text'])
y = df['label']

model = MultinomialNB()
model.fit(X, y)

pickle.dump(model, open("model/spam_model.pkl", "wb"))
pickle.dump(vectorizer, open("model/vectorizer.pkl", "wb"))

print("Model trained successfully!")