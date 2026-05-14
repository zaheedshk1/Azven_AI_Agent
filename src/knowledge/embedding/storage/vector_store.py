import json
import os
import numpy as np
from typing import List, Dict, Any, Optional, Tuple
from src.knowledge.embedding.models.embedding_model import EmbeddingModel

class VectorStore:
    """
    Lightweight local vector storage and similarity search.
    """
    def __init__(self, storage_path: str = "src/knowledge/data/vector_db/vector_store.json"):
        self.storage_path = storage_path
        self.embeddings: List[EmbeddingModel] = []
        self._vectors: Optional[np.ndarray] = None
        self.load()

    def load(self):
        """Loads embeddings from local storage."""
        if not os.path.exists(self.storage_path):
            self.embeddings = []
            return

        try:
            with open(self.storage_path, 'r') as f:
                data = json.load(f)
                self.embeddings = [EmbeddingModel(**item) for item in data]
                self._update_cache()
        except (json.JSONDecodeError, Exception) as e:
            print(f"VectorStore: Error loading storage: {e}")
            self.embeddings = []

    def save(self):
        """Persists embeddings to local storage."""
        os.makedirs(os.path.dirname(self.storage_path), exist_ok=True)
        with open(self.storage_path, 'w') as f:
            json.dump([e.dict() for e in self.embeddings], f, indent=2)

    def _update_cache(self):
        """Updates the numpy cache for faster searching."""
        if not self.embeddings:
            self._vectors = None
            return
        self._vectors = np.array([e.vector for e in self.embeddings])

    def add_embedding(self, embedding: EmbeddingModel):
        """Adds a single embedding to the store."""
        # Check if already exists by rule_id and text to avoid duplicates
        for existing in self.embeddings:
            if existing.rule_id == embedding.rule_id and existing.text == embedding.text:
                return
        
        self.embeddings.append(embedding)
        self._update_cache()

    def add_batch(self, embeddings: List[EmbeddingModel]):
        """Adds multiple embeddings."""
        for e in embeddings:
            self.add_embedding(e)
        self._update_cache()

    def similarity_search(self, query_vector: List[float], top_k: int = 5) -> List[Tuple[EmbeddingModel, float]]:
        """
        Performs cosine similarity search.
        Returns List of (EmbeddingModel, score).
        """
        if self._vectors is None or len(self._vectors) == 0:
            return []

        q_vec = np.array(query_vector)
        # Dot product since vectors are normalized
        scores = np.dot(self._vectors, q_vec)
        
        # Get top k indices
        top_indices = np.argsort(scores)[-top_k:][::-1]
        
        results = []
        for idx in top_indices:
            results.append((self.embeddings[idx], float(scores[idx])))
        
        return results

    def clear(self):
        """Clears the store."""
        self.embeddings = []
        self._vectors = None
        if os.path.exists(self.storage_path):
            os.remove(self.storage_path)
