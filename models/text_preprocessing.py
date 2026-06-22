import nltk

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

nltk.download("punkt")
nltk.download("stopwords")
nltk.download("wordnet")

def preprocess_text(text):

    tokens = word_tokenize(text)

    stop_words = set(stopwords.words("english"))

    lemmatizer = WordNetLemmatizer()

    clean_words = []

    for word in tokens:

        if word.isalpha():

            if word.lower() not in stop_words:

                lemma = lemmatizer.lemmatize(
                    word.lower()
                )

                clean_words.append(lemma)

    return clean_words