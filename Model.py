import pandas as pd
import re
import numpy as np
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer, HashingVectorizer
from sklearn.linear_model import SGDClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics.pairwise import cosine_similarity
import nltk

nltk.download('stopwords')

class TicketSystem:
    def __init__(self, dataset_path):
        self.stop_words = set(stopwords.words('english'))

        self.df = pd.read_csv(dataset_path)
        self.df.columns = self.df.columns.str.strip()
        self.df = self.df.dropna(subset=['Ticket Description', 'Ticket Priority'])

        self.df['cleaned'] = self.df['Ticket Description'].apply(self.clean_text)

        # Retrieval
        self.tfidf = TfidfVectorizer()
        self.matrix = self.tfidf.fit_transform(self.df['cleaned'])

        # Online Classifier
        self.hash_vec = HashingVectorizer(n_features=10000)
        self.model = SGDClassifier(loss="log_loss")
        self.encoder = LabelEncoder()

        labels = self.df['Ticket Priority'].str.lower()
        encoded = self.encoder.fit_transform(labels)
        X = self.hash_vec.transform(self.df['cleaned'])

        self.model.partial_fit(X, encoded, classes=np.unique(encoded))

    def clean_text(self, text):
        text = str(text).lower()
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        words = text.split()
        words = [w for w in words if w not in self.stop_words]
        return " ".join(words)

    def predict_priority(self, text):
        cleaned = self.clean_text(text)
        X = self.hash_vec.transform([cleaned])
        pred = self.model.predict(X)
        return self.encoder.inverse_transform(pred)[0]

    def retrieve_similar(self, text):
        cleaned = self.clean_text(text)
        vec = self.tfidf.transform([cleaned])
        sim = cosine_similarity(vec, self.matrix)
        idx = sim.flatten().argmax()
        return self.df.iloc[idx]['Ticket Description']

    def update_model(self, text, correct_label):
        cleaned = self.clean_text(text)
        correct_label = correct_label.lower()

        encoded = self.encoder.transform([correct_label])
        X = self.hash_vec.transform([cleaned])
        self.model.partial_fit(X, encoded)