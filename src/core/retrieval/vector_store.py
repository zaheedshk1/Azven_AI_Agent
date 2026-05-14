import chromadb
from chromadb.config import Settings
from typing import List, Dict, Any

class VectorStore:
    def __init__(self, path: str = "./data/vector_db"):
        self.client = chromadb.PersistentClient(path=path)
        self.collection = self.client.get_or_create_collection(name="clauses")

    def add_chunks(self, chunks: List[Dict[str, Any]], embeddings: List[List[float]]):
        """Adds chunks and their embeddings to the vector store."""
        ids = [f"id_{i}_{chunk['source']}" for i, chunk in enumerate(chunks)]
        documents = [chunk["text"] for chunk in chunks]
        metadatas = [{"source": chunk["source"], "start_index": chunk["start_index"]} for chunk in chunks]
        
        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents,
            metadatas=metadatas
        )

    def search(self, query_embedding: List[float], n_results: int = 3) -> List[Dict[str, Any]]:
        """Searches for relevant chunks based on query embedding."""
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )
        
        formatted_results = []
        for i in range(len(results["ids"][0])):
            formatted_results.append({
                "id": results["ids"][0][i],
                "text": results["documents"][0][i],
                "metadata": results["metadatas"][0][i],
                "distance": results["distances"][0][i]
            })
        return formatted_results
