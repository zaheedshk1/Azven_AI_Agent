import os
import json
import pytest
from fastapi.testclient import TestClient
from src.api.main import app
from src.knowledge.memory.engine.memory_engine import MemoryEngine
from src.knowledge.memory.storage.memory_store import MemoryStore
from src.knowledge.memory.engine.integrity_validator import IntegrityValidator
from src.knowledge.memory.models.memory_model import MemoryModel

client = TestClient(app)

@pytest.fixture
def memory_engine():
    # Use a temporary storage for testing
    test_storage_path = "src/knowledge/data/memory/test_memory_store.json"
    if os.path.exists(test_storage_path):
        os.remove(test_storage_path)
    
    store = MemoryStore(storage_path=test_storage_path)
    engine = MemoryEngine(memory_store=store)
    yield engine
    
    # Cleanup
    if os.path.exists(test_storage_path):
        os.remove(test_storage_path)

def test_memory_persistence(memory_engine):
    """Verify that memory entries can be saved and loaded."""
    entry = MemoryModel(
        knowledge_type="RULE",
        source="TEST_SOURCE",
        version="1.0.0",
        checksum="test_checksum_123",
        metadata={"test": "data"}
    )
    memory_engine.store.add_entry(entry)
    
    # Reload store
    new_store = MemoryStore(storage_path=memory_engine.store.storage_path)
    loaded_entry = new_store.get_entry(entry.memory_id)
    
    assert loaded_entry is not None
    assert loaded_entry.checksum == "test_checksum_123"
    assert loaded_entry.knowledge_type == "RULE"

def test_duplicate_prevention(memory_engine):
    """Verify that duplicates are detected by checksum."""
    entry1 = MemoryModel(
        knowledge_type="RULE",
        source="TEST_SOURCE",
        version="1.0.0",
        checksum="duplicate_checksum",
        metadata={"id": "1"}
    )
    memory_engine.store.add_entry(entry1)
    
    # Try to find by checksum
    existing = memory_engine.store.get_by_checksum("duplicate_checksum")
    assert existing is not None
    assert existing.memory_id == entry1.memory_id

def test_memory_sync_engine(memory_engine):
    """Verify that consolidation logic works."""
    results = memory_engine.consolidate_knowledge()
    
    assert "new_entries" in results
    assert "rules_processed" in results
    assert results["rules_processed"] > 0
    
    status = memory_engine.get_status()
    assert status["total_entries"] > 0

def test_integrity_validator(memory_engine):
    """Verify that the integrity validator detects issues."""
    validator = IntegrityValidator(memory_store=memory_engine.store)
    
    # Add a broken entry (broken embedding ref)
    entry = MemoryModel(
        knowledge_type="RULE",
        source="BROKEN_SOURCE",
        version="1.0.0",
        checksum="broken_checksum",
        embedding_refs=["non_existent_emb"]
    )
    memory_engine.store.add_entry(entry)
    
    validation_results = validator.validate_all()
    assert len(validation_results["broken_embedding_refs"]) > 0
    assert validation_results["integrity_score"] < 100.0

def test_memory_api_status():
    """Verify memory status API."""
    response = client.get("/memory/status")
    assert response.status_code == 200
    assert response.json()["status"] == "success"

def test_memory_api_sync():
    """Verify memory sync API."""
    response = client.post("/memory/sync")
    assert response.status_code == 200
    assert response.json()["status"] == "success"
    assert "results" in response.json()

def test_memory_api_validate():
    """Verify memory validation API."""
    response = client.post("/memory/validate")
    assert response.status_code == 200
    assert response.json()["status"] == "success"
    assert "validation" in response.json()

def test_existing_systems_stability():
    """Verify that existing systems still work."""
    # Check knowledge repo
    response = client.get("/knowledge/rules")
    assert response.status_code == 200
    
    # Check graph
    response = client.get("/graph/nodes")
    assert response.status_code == 200
    
    # Check embedding
    response = client.get("/embedding/status")
    assert response.status_code == 200
