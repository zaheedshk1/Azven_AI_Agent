import pytest
import os
import json
import numpy as np
from src.knowledge.embedding.engine.embedding_engine import EmbeddingEngine
from src.knowledge.embedding.storage.vector_store import VectorStore
from src.knowledge.embedding.engine.retrieval_engine import RetrievalEngine
from src.knowledge.embedding.models.embedding_model import EmbeddingModel

@pytest.fixture
def temp_vector_store(tmp_path):
    storage_path = str(tmp_path / "test_vector_store.json")
    return VectorStore(storage_path)

def test_embedding_generation():
    engine = EmbeddingEngine()
    text = "fire escape width"
    vec = engine.generate_embedding(text)
    assert isinstance(vec, list)
    assert len(vec) == 384 # all-MiniLM-L6-v2 dimension
    # Test normalization
    assert np.isclose(np.linalg.norm(vec), 1.0)

def test_vector_store_save_load(temp_vector_store):
    model = EmbeddingModel(
        embedding_id="1",
        rule_id="R1",
        text="test text",
        vector=[0.1] * 384,
        metadata={"test": True}
    )
    temp_vector_store.add_embedding(model)
    temp_vector_store.save()
    
    new_store = VectorStore(temp_vector_store.storage_path)
    assert len(new_store.embeddings) == 1
    assert new_store.embeddings[0].rule_id == "R1"

def test_similarity_search(temp_vector_store):
    # Setup some vectors
    v1 = [1.0, 0.0] + [0.0] * 382
    v2 = [0.8, 0.2] + [0.0] * 382
    v3 = [0.0, 1.0] + [0.0] * 382
    
    # Normalize
    v1 = (np.array(v1) / np.linalg.norm(v1)).tolist()
    v2 = (np.array(v2) / np.linalg.norm(v2)).tolist()
    v3 = (np.array(v3) / np.linalg.norm(v3)).tolist()

    temp_vector_store.add_embedding(EmbeddingModel(embedding_id="1", rule_id="A", text="A", vector=v1))
    temp_vector_store.add_embedding(EmbeddingModel(embedding_id="2", rule_id="B", text="B", vector=v2))
    temp_vector_store.add_embedding(EmbeddingModel(embedding_id="3", rule_id="C", text="C", vector=v3))
    
    # Search with v1
    results = temp_vector_store.similarity_search(v1, top_k=2)
    assert results[0][0].rule_id == "A"
    assert results[1][0].rule_id == "B"
    assert results[0][1] > results[1][1]

def test_retrieval_engine_index_and_search():
    retrieval = RetrievalEngine()
    # Clear existing if any for clean test
    retrieval.vector_store.clear()
    
    # Index everything
    count = retrieval.index_all()
    assert count > 0
    
    # Semantic search
    query = "fire safety exit"
    results = retrieval.semantic_search(query, top_k=3)
    assert len(results) <= 3
    assert len(results) > 0
    # The result should be related to fire safety or exit
    # We can check metadata
    assert any(res["metadata"]["type"] in ["RULE", "CONCEPT"] for res in results)

def test_api_integration():
    from fastapi.testclient import TestClient
    from src.api.main import app
    
    client = TestClient(app)
    
    # Test status
    response = client.get("/embedding/status")
    assert response.status_code == 200
    assert "indexed_items" in response.json()
    
    # Test indexing
    response = client.post("/embedding/index")
    assert response.status_code == 200
    assert response.json()["status"] == "success"
    
    # Test search
    response = client.get("/embedding/search?q=corridor width")
    assert response.status_code == 200
    results = response.json()["results"]
    assert len(results) > 0
    
    # Test similarity
    rule_id = results[0]["rule_id"]
    response = client.get(f"/embedding/similar/{rule_id}")
    assert response.status_code == 200
    assert "similar" in response.json()

if __name__ == "__main__":
    pytest.main([__file__])
