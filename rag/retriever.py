import os
from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np
from typing import List

class SimpleRetriever:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.docs = []
        self.doc_names = []
        self.vectorizer = None
        self.doc_vectors = None

    def load(self):
        files = [os.path.join(self.data_dir,f) for f in os.listdir(self.data_dir) if f.endswith(".txt")]
        for f in files:
            with open(f, "r", encoding="utf-8") as fh:
                self.docs.append(fh.read())
                self.doc_names.append(os.path.basename(f))
        self.vectorizer = TfidfVectorizer(max_features=2000)
        self.doc_vectors = self.vectorizer.fit_transform(self.docs)

    def query(self, q:str, top_k=3):
        vec = self.vectorizer.transform([q])
        scores = (self.doc_vectors * vec.T).toarray().squeeze()
        idx = np.argsort(-scores)[:top_k]
        return [{"name": self.doc_names[i], "score": float(scores[i]), "text": self.docs[i][:600]} for i in idx]
