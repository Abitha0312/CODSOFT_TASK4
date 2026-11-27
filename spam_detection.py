import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Load and clean dataset
data = pd.read_csv("spam.csv", encoding="latin-1")
data = data[['v1', 'v2']]
data.columns = ['label', 'message']
data = data.drop_duplicates()

# Convert labels into numbers
data['label'] = data['label'].map({'ham': 0, 'spam': 1})

# Separate messages and labels
X = data['message']
y = data['label']

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Convert text into TF-IDF features
tfidf = TfidfVectorizer(stop_words='english')
X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

# Train model
model = MultinomialNB()
model.fit(X_train_tfidf, y_train)

# Evaluate model
y_pred = model.predict(X_test_tfidf)

print("MODEL EVALUATION")
print("----------------")
print("Accuracy:", round(accuracy_score(y_test, y_pred) * 100, 2), "%")
print(classification_report(y_test, y_pred, target_names=['Ham', 'Spam']))

# Confusion matrix
cm = confusion_matrix(y_test, y_pred)

sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
            xticklabels=['Ham', 'Spam'],
            yticklabels=['Ham', 'Spam'])

plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Spam SMS Detection - Confusion Matrix")
plt.show()

# Test custom messages
test_messages = [
    "Hey, how are you?",
    "Congratulations! You have won a free prize. Call now!",
    "Can we meet tomorrow?",
    "URGENT! Claim your cash reward now!"
]

print("\nCUSTOM MESSAGE PREDICTIONS")
print("--------------------------")

for message in test_messages:
    message_tfidf = tfidf.transform([message])
    prediction = model.predict(message_tfidf)[0]

    if prediction == 1:
        print(message, "-> SPAM")
    else:
        print(message, "-> HAM")