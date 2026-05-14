from typing import List, Dict, Any, Optional
from src.core.retrieval.loader import DocumentLoader
from src.core.retrieval.chunker import Chunker
from src.core.retrieval.embedder import Embedder
from src.core.retrieval.vector_store import VectorStore

class Retriever:
    def __init__(self, data_dir: str = "data/documents", db_path: str = "./data/vector_db"):
        self.loader = DocumentLoader(data_dir)
        self.chunker = Chunker()
        self.embedder = Embedder()
        self.vector_store = VectorStore(db_path)

    def ingest(self):
        """Full ingestion pipeline: load, chunk, embed, and store."""
        print("Starting ingestion...")
        docs = self.loader.load_documents()
        if not docs:
            print("No documents found to ingest.")
            return
        
        chunks = self.chunker.chunk_documents(docs)
        print(f"Created {len(chunks)} chunks.")
        
        texts = [c["text"] for c in chunks]
        embeddings = self.embedder.generate_embeddings(texts)
        
        self.vector_store.add_chunks(chunks, embeddings)
        print("Ingestion complete.")

    def retrieve(self, query: str, n_results: int = 3, jurisdiction: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Retrieves relevant clauses for a query.
        If jurisdiction is specified, it weights or filters results.
        For simple rule-based, we'll just filter by source filename containing jurisdiction.
        """
        query_embedding = self.embedder.generate_embeddings([query])[0]
        results = self.vector_store.search(query_embedding, n_results * 2) # Get more to allow filtering
        
        clauses = []
        for r in results:
            source = r["metadata"]["source"].upper()
            
            # Filter by jurisdiction if requested
            if jurisdiction:
                j_upper = jurisdiction.upper()
                # Check if jurisdiction keyword is in source filename
                if j_upper not in source:
                    continue

            clauses.append({
                "text": r["text"],
                "source": r["metadata"]["source"],
                "section": "Unknown" 
            })
            
            if len(clauses) >= n_results:
                break

        return clauses
