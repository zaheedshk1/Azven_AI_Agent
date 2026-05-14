import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_query_success():
    payload = {"query": "Validate 1000mm corridor, 1200mm staircase, 50 occupancy for residential as per NBC"}
    response = client.post("/query", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["verdict"] == "PASS"
    assert "explanation" in data
    assert "NBC" in data["version"]

def test_validate_no_explanation():
    payload = {"query": "Validate 1000mm corridor, 1200mm staircase, 50 occupancy for residential as per NBC"}
    response = client.post("/validate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["verdict"] == "PASS"
    # When include_explanation is False, the OutputAssembler might use response.content as explanation 
    # if response.explanation is None. Let's check orchestrator.py
    # response = agent.validate(...)
    # if include_explanation and response.verdict: ...
    # return self.assembler.assemble(response)
    # assembler.py: explanation=response.explanation or response.content
    # FinalResponse content in agent.py is "All architectural requirements met."
    assert "All architectural" in data["explanation"]
    assert "recommendation" in data
    assert data["recommendation"] == "No recommendation provided."

def test_explain_only():
    payload = {
        "query": "Why did it fail?",
        "verdict_is_allowed": False,
        "verdict_reason": "Too narrow",
        "clauses": ["NBC Section 4.2"]
    }
    response = client.post("/explain", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["verdict"] == "FAIL"
    assert data["explanation"] is not None
    assert data["recommendation"] is not None
