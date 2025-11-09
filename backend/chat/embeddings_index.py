import os
import pickle
from typing import List

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

class EmbeddingsIndex:
    def __init__(self, index_path='embeddings.index'):
        self.index_path = index_path
        self.index = None
        self.metadata = []
        self._load()

    def _load(self):
        if os.path.exists(self.index_path):
            with open(self.index_path, 'rb') as f:
                data = pickle.load(f)
                self.index = data.get('index')
                self.metadata = data.get('metadata', [])

    def _save(self):
        with open(self.index_path, 'wb') as f:
            pickle.dump({'index': self.index, 'metadata': self.metadata}, f)

    def _embed(self, texts: List[str]):
        try:
            import openai
            openai.api_key = OPENAI_API_KEY
            resp = openai.Embedding.create(input=texts, model='text-embedding-3-small')
            vecs = [e['embedding'] for e in resp['data']]
            return vecs
        except Exception as e:
            # Fallback: naive hashing-to-vector (not semantic) - for demo only
            vecs = []
            for t in texts:
                vec = [float(ord(c) % 127)/127.0 for c in t[:128]]
                vecs.append(vec)
            return vecs

    def build_index(self, items):
        # For simplicity, store items and embeddings in pickle; use FAISS if available
        vecs = self._embed([it['text'] for it in items])
        self.index = vecs
        self.metadata = items
        self._save()

    def add_item(self, item):
        v = self._embed([item['text']])[0]
        if self.index is None:
            self.index = [v]
        else:
            self.index.append(v)
        self.metadata.append(item)
        self._save()

    def search(self, query, top_k=5):
        qv = self._embed([query])[0]
        # naive cosine-like scoring for demo
        def score(a,b):
            la = sum(x*x for x in a) ** 0.5
            lb = sum(x*x for x in b) ** 0.5
            dot = sum(x*y for x,y in zip(a, b[:len(a)]))
            if la==0 or lb==0:
                return 0
            return dot/(la*lb)
        scores = []
        for i, v in enumerate(self.index or []):
            scores.append((i, score(qv, v)))
        scores.sort(key=lambda x: x[1], reverse=True)
        results = []
        for idx, sc in scores[:top_k]:
            md = self.metadata[idx].copy()
            md['score'] = float(sc)
            results.append(md)
        return results
