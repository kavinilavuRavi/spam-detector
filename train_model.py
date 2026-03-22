import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle
import os

# Load dataset
data = pd.read_csv("spam.csv", sep="\t", header=None, names=["label","message"])

print("Dataset loaded:", data.shape)

# Convert labels
data['label'] = data['label'].map({'ham':0,'spam':1})

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    data['message'], data['label'], test_size=0.2, random_state=42
)

# Vectorize text
vectorizer = CountVectorizer()
X_train_vector = vectorizer.fit_transform(X_train)

# Train model
model = MultinomialNB()
model.fit(X_train_vector, y_train)

# Create model folder
os.makedirs("model", exist_ok=True)

# Save model
pickle.dump(model, open("model/model.pkl", "wb"))
pickle.dump(vectorizer, open("model/vectorizer.pkl", "wb"))

print("Model trained successfully")