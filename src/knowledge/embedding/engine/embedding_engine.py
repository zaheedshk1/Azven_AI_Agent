from typing import List, Optional, Union
from sentence_transformers import SentenceTransformer
import numpy as np

class EmbeddingEngine:
    """
    Engine for generating semantic embeddings from architectural text.
    Uses local sentence-transformers models.
    """
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        # Load model locally
        self.model = SentenceTransformer(model_name)
        self.model_name = model_name

    def generate_embedding(self, text: str) -> List[float]:
        """Generates a single vector for the given text."""
        embedding = self.model.encode(text, convert_to_numpy=True)
        # Normalize for cosine similarity
        norm = np.linalg.norm(embedding)
        if norm > 0:
            embedding = embedding / norm
        return embedding.tolist()

    def generate_batch_embeddings(self, texts: List[str]) -> List[List[float]]:
        """Generates multiple vectors for a list of texts."""
        embeddings = self.model.encode(texts, convert_to_numpy=True)
        # Normalize all
        norms = np.linalg.norm(embeddings, axis=1, keepdims=True)
        embeddings = np.where(norms > 0, embeddings / norms, embeddings)
        return embeddings.tolist()

    def get_model_info(self) -> dict:
        return {
            "model_name": self.model_name,
            "dimension": self.model.get_sentence_embedding_dimension()
        }
