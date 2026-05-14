import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_api_ontology_analyze():
    response = client.get("/builder/ontology/analyze")
    assert response.status_code == 200
    data = response.json()
    assert "phases" in data

def test_api_activity_analyze():
    payload = {"name": "Internal piping", "complexity": "HIGH"}
    response = client.post("/builder/ontology/activity/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["trade"] == "PLUMBING"

def test_api_contractor_profile():
    payload = {"name": "Master Painters", "specialization": ["PAINTING"], "reliability": 0.95}
    response = client.post("/builder/ontology/contractor/profile", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["profile"]["reliability_score"] == 0.95
