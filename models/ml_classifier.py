import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB


# Load Dataset
data = pd.read_csv("contract_dataset.csv")


# Features and Labels
X_text = data["text"]
y = data["label"]


# Improved TF-IDF Vectorizer
vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2),
    min_df=2
)

X = vectorizer.fit_transform(X_text)


# Improved Naive Bayes Model
model = MultinomialNB(alpha=0.1)

model.fit(X, y)


# Display Dataset Information
print("\n========== DATASET INFO ==========")
print("Total Documents:", len(data))
print("\nDocument Distribution:\n")
print(data["label"].value_counts())
print("==================================\n")


def classify_document_ml(text):

    # Transform input document
    test = vectorizer.transform([text])

    # Predict Class
    prediction = model.predict(test)[0]

    # Get Class Probabilities
    probabilities = model.predict_proba(test)[0]

    # Highest Probability
    confidence = max(probabilities) * 100

    # Debug Output
    print("\n========== ML DEBUG ==========")

    print("Predicted Class:", prediction)

    print("\nClass Probabilities:\n")

    for label, prob in zip(model.classes_, probabilities):

        print(f"{label}: {round(prob * 100, 2)}%")

    print("\nHighest Confidence:", round(confidence, 2), "%")

    print("==============================\n")

    return prediction, round(confidence, 2)