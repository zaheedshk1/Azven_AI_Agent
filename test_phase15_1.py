import json
import os
from fastapi.testclient import TestClient
from src.api.main import app
from src.knowledge.repository.knowledge_repository import knowledge_repo
from src.knowledge.models.rule_model import RuleModel

client = TestClient(app)

def test_knowledge_repository_loading():
    print("\nTesting Knowledge Repository Loading...")
    rules = knowledge_repo.get_all_rules()
    assert len(rules) >= 5
    print(f"✔ Successfully loaded {len(rules)} rules.")
    
    # Check if they are RuleModel objects
    assert isinstance(rules[0], RuleModel)
    print("✔ Rules correctly parsed into RuleModel objects.")

def test_knowledge_api_rules():
    print("\nTesting GET /knowledge/rules...")
    response = client.get("/knowledge/rules")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert len(data["data"]) >= 5
    print(f"✔ API returned {len(data['data'])} rules.")

def test_knowledge_api_search():
    print("\nTesting GET /knowledge/search?q=corridor...")
    response = client.get("/knowledge/search?q=corridor")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert len(data["data"]) >= 1
    assert "Corridor" in data["data"][0]["title"]
    print(f"✔ Search found {len(data['data'])} rules for 'corridor'.")

def test_knowledge_api_jurisdiction():
    print("\nTesting GET /knowledge/jurisdiction/NBC...")
    response = client.get("/knowledge/jurisdiction/NBC")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert len(data["data"]) >= 5
    for rule in data["data"]:
        assert rule["jurisdiction"] == "NBC"
    print(f"✔ Jurisdiction search found {len(data['data'])} NBC rules.")

def test_knowledge_api_get_by_id():
    rule_id = "NBC_2016_4.2_CORRIDOR_RES"
    print(f"\nTesting GET /knowledge/rules/{rule_id}...")
    response = client.get(f"/knowledge/rules/{rule_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["rule_id"] == rule_id
    print(f"✔ Successfully retrieved rule by ID: {rule_id}")

def test_knowledge_api_invalid_id():
    print("\nTesting GET /knowledge/rules/INVALID_ID...")
    response = client.get("/knowledge/rules/INVALID_ID")
    assert response.status_code == 404
    print("✔ Correctly received 404 for invalid rule ID.")

def test_existing_system_stability():
    print("\nVerifying existing system stability...")
    # Test health
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["success"] is True
    print("✔ Existing /health endpoint still works.")
    
    # Test history (should be empty or have data from previous tests)
    response = client.get("/history")
    assert response.status_code == 200
    assert response.json()["success"] is True
    print("✔ Existing /history endpoint still works.")

if __name__ == "__main__":
    print("=== PHASE 15.1: KNOWLEDGE REPOSITORY FOUNDATION VALIDATION ===")
    try:
        test_knowledge_repository_loading()
        test_knowledge_api_rules()
        test_knowledge_api_search()
        test_knowledge_api_jurisdiction()
        test_knowledge_api_get_by_id()
        test_knowledge_api_invalid_id()
        test_existing_system_stability()
        print("\n✅ PHASE 15.1 VALIDATION SUCCESSFUL!")
    except Exception as e:
        print(f"\n❌ VALIDATION FAILED: {e}")
        import traceback
        traceback.print_exc()
