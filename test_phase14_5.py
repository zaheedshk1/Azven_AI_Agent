import json
import os
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_multi_agent_flow():
    print("=== PHASE 14.5: MULTI-AGENT FOUNDATION VALIDATION ===")
    
    # 1. Test Validation via Orchestrator
    print("\nTesting validation via AgentOrchestrator...")
    payload = {
        "context": {
            "project_name": "Multi-Agent Test Project",
            "building_type": "residential",
            "jurisdiction": "NBC",
            "occupancy": 120
        },
        "items": ["corridor width 950mm"]
    }
    response = client.post("/project/validate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    print("✔ ValidationAgent and AuditAgent executed successfully via orchestrator.")

    # 2. Test History via HistoryAgent
    print("\nTesting history retrieval via HistoryAgent...")
    response = client.get("/history?project_name=Multi-Agent Test Project")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["total"] >= 1
    record = data["data"]["records"][0]
    assert record["project_name"] == "Multi-Agent Test Project"
    print(f"✔ HistoryAgent retrieved record for: {record['project_name']}")

    # 3. Test Single Record Lookup
    request_id = record["request_id"]
    print(f"\nTesting single record lookup for {request_id}...")
    response = client.get(f"/history/{request_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["request_id"] == request_id
    print("✔ HistoryAgent (get_by_id) executed successfully.")

    # 4. Verify Registry
    print("\nVerifying Agent Registry...")
    from src.agents.registry import agent_registry
    agents = agent_registry.list_agents()
    print(f"Registered Agents: {agents}")
    assert "validation" in agents
    assert "rule" in agents
    assert "audit" in agents
    assert "history" in agents
    print("✔ Agent registry contains all required foundation agents.")

    print("\n✅ PHASE 14.5 VALIDATION SUCCESSFUL!")

if __name__ == "__main__":
    test_multi_agent_flow()
