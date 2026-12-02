
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


class ASHBrain:

    def __init__(self):

        self.model = Pipeline([
            (
                "vectorizer",
                TfidfVectorizer(
                    lowercase=True,
                    ngram_range=(1, 2)
                )
            ),
            (
                "classifier",
                LogisticRegression(
                    max_iter=1000,
                    random_state=42
                )
            )
        ])

        self.is_trained = False

    def train(self, texts, labels):

        self.model.fit(texts, labels)
        self.is_trained = True

    def predict(self, text):

        if not self.is_trained:
            raise RuntimeError(
                "ASH's brain has not been trained yet."
            )

        return self.model.predict([text])[0]
