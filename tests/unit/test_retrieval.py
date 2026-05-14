import pytest
import os
import shutil
from src.core.retrieval.retriever import Retriever

@pytest.fixture
def temp_data(tmp_path):
    # Setup temporary documents
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    
    with open(data_dir / "test_doc.txt", "w") as f:
        f.write("The minimum corridor width is 900mm for residential projects.")
    
    db_path = tmp_path / "db"
    return str(data_dir), str(db_path)

def test_retrieval_flow(temp_data):
    data_dir, db_path = temp_data
    retriever = Retriever(data_dir=data_dir, db_path=db_path)
    
    # Test Ingestion
    retriever.ingest()
    
    # Test Retrieval
    results = retriever.retrieve("corridor width")
    assert len(results) > 0
    assert "900mm" in results[0]["text"]
    assert results[0]["source"] == "test_doc.txt"

def test_retrieval_multiple_domains(temp_data):
    data_dir, db_path = temp_data
    
    # Add legal doc
    with open(os.path.join(data_dir, "legal.txt"), "w") as f:
        f.write("Termination notice period must be at least 30 days.")
        
    retriever = Retriever(data_dir=data_dir, db_path=db_path)
    retriever.ingest()
    
    # Query architecture
    arch_res = retriever.retrieve("corridor width")
    assert "900mm" in arch_res[0]["text"]
    
    # Query legal
    legal_res = retriever.retrieve("notice period")
    assert "30 days" in legal_res[0]["text"]
