import uuid
from typing import List, Dict, Any, Optional
from src.knowledge.embedding.engine.embedding_engine import EmbeddingEngine
from src.knowledge.embedding.storage.vector_store import VectorStore
from src.knowledge.embedding.models.embedding_model import EmbeddingModel
from src.knowledge.repository.knowledge_repository import knowledge_repo
from src.knowledge.graph.engine.semantic_engine import SemanticEngine

class RetrievalEngine:
    """
    Orchestrates embedding generation and vector retrieval.
    Connects knowledge repository and semantic graph to vector memory.
    """
    def __init__(self, 
                 embedding_engine: Optional[EmbeddingEngine] = None,
                 vector_store: Optional[VectorStore] = None):
        self.embedding_engine = embedding_engine or EmbeddingEngine()
        self.vector_store = vector_store or VectorStore()
        self.semantic_engine = SemanticEngine()

    def semantic_search(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """Searches for semantically similar rules or concepts."""
        query_vector = self.embedding_engine.generate_embedding(query)
        results = self.vector_store.similarity_search(query_vector, top_k=top_k)
        
        output = []
        for model, score in results:
            output.append({
                "rule_id": model.rule_id,
                "text": model.text,
                "score": score,
                "metadata": model.metadata
            })
        return output

    def get_similar_rules(self, rule_id: str, top_k: int = 3) -> List[Dict[str, Any]]:
        """Finds rules similar to a given rule ID."""
        # Find the embedding for this rule_id
        source_embedding = None
        for e in self.vector_store.embeddings:
            if e.rule_id == rule_id:
                source_embedding = e
                break
        
        if not source_embedding:
            return []

        results = self.vector_store.similarity_search(source_embedding.vector, top_k=top_k + 1)
        
        output = []
        for model, score in results:
            if model.rule_id == rule_id:
                continue # Skip self
            output.append({
                "rule_id": model.rule_id,
                "text": model.text,
                "score": score,
                "metadata": model.metadata
            })
        return output[:top_k]

    def index_repository(self):
        """Indexes all rules from the Knowledge Repository."""
        rules = knowledge_repo.get_all_rules()
        embeddings_to_add = []
        
        for rule in rules:
            # Create a rich text representation for embedding
            text_to_embed = f"{rule.title}: {rule.description}. Category: {rule.category}. Tags: {', '.join(rule.tags)}"
            vector = self.embedding_engine.generate_embedding(text_to_embed)
            
            model = EmbeddingModel(
                embedding_id=str(uuid.uuid4()),
                rule_id=rule.rule_id,
                text=text_to_embed,
                vector=vector,
                metadata={
                    "source": "repository",
                    "jurisdiction": rule.jurisdiction,
                    "category": rule.category,
                    "type": "RULE"
                }
            )
            embeddings_to_add.append(model)
        
        self.vector_store.add_batch(embeddings_to_add)
        self.vector_store.save()
        return len(embeddings_to_add)

    def index_graph(self):
        """Indexes all concepts from the Semantic Graph."""
        nodes = self.semantic_engine.nodes
        embeddings_to_add = []
        
        for node_id, node in nodes.items():
            text_to_embed = f"{node.name}: {node.description}. Tags: {', '.join(node.tags)}"
            vector = self.embedding_engine.generate_embedding(text_to_embed)
            
            model = EmbeddingModel(
                embedding_id=str(uuid.uuid4()),
                rule_id=node.node_id,
                text=text_to_embed,
                vector=vector,
                metadata={
                    "source": "graph",
                    "node_type": node.node_type,
                    "type": "CONCEPT"
                }
            )
            embeddings_to_add.append(model)
        
        self.vector_store.add_batch(embeddings_to_add)
        self.vector_store.save()
        return len(embeddings_to_add)

    def index_all(self):
        """Full re-indexing of all knowledge sources."""
        count = 0
        count += self.index_repository()
        count += self.index_graph()
        return count
