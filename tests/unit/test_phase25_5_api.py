import pytest
from fastapi.testclient import TestClient
from src.api.main import app
from src.client_ai.memory.models.memory_models import MemoryDomain, PreferenceSignal

client = TestClient(app)

def test_memory_api_flow():
    client_id = "TEST_CLIENT_API"
    
    # 1. Get profile
    resp = client.get(f"/client/memory/profile/{client_id}")
    assert resp.status_code == 200
    assert resp.json()["client_id"] == client_id
    
    # 2. Record preference
    pref = {
        "project_id": "P1",
        "domain": "STYLE",
        "key": "MINIMAL",
        "value": None,
        "signal": "POSITIVE",
        "confidence": 1.0,
        "context": {"minimalism_score": 0.9}
    }
    resp = client.post(f"/client/memory/preference/{client_id}", json=pref)
    assert resp.status_code == 200
    assert resp.json()["domain"] == "STYLE"
    
    # 3. Get insights
    resp = client.get(f"/client/memory/insights/{client_id}")
    assert resp.status_code == 200
    assert "insights" in resp.json()
