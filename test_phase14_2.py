import json
import os
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_history_api():
    print("=== PHASE 14.2: HISTORY API VALIDATION ===")
    
    # 1. Ensure we have data in the DB
    # We trigger a validation first to guarantee at least one record
    payload = {
        "context": {
            "project_name": "History API Test Project",
            "building_type": "residential",
            "jurisdiction": "NBC",
            "occupancy": 150
        },
        "items": ["corridor width 1100mm"]
    }
    print("Triggering a validation to ensure data exists...")
    client.post("/project/validate", json=payload)
    
    # 2. Test GET /history
    print("\nTesting GET /history...")
    response = client.get("/history")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "total" in data["data"]
    assert "records" in data["data"]
    assert len(data["data"]["records"]) >= 1
    
    latest_record = data["data"]["records"][0]
    print(f"Latest record found: {latest_record['request_id']} for project {latest_record['project_name']}")
    
    # 3. Test GET /history?verdict=FAIL
    print("\nTesting GET /history?verdict=FAIL...")
    response = client.get("/history?verdict=FAIL")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    for record in data["data"]["records"]:
        assert record["verdict"] == "FAIL"
    print(f"Found {data['data']['total']} FAIL records")

    # 4. Test GET /history?project_name=History API Test Project
    print("\nTesting GET /history?project_name=History API Test Project...")
    response = client.get("/history?project_name=History API Test Project")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["total"] >= 1
    for record in data["data"]["records"]:
        assert record["project_name"] == "History API Test Project"
    print(f"Found {data['data']['total']} records for 'History API Test Project'")

    # 5. Test GET /history/{request_id}
    request_id = latest_record["request_id"]
    print(f"\nTesting GET /history/{request_id}...")
    response = client.get(f"/history/{request_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["request_id"] == request_id
    assert isinstance(data["data"]["rules_applied"], list)
    print(f"Record retrieved successfully. Request ID: {data['data']['request_id']}")
    print(f"Rules applied (as list): {data['data']['rules_applied']}")

    # 6. Test GET /history/invalid_id
    print("\nTesting GET /history/non_existent_id...")
    response = client.get("/history/non_existent_id")
    assert response.status_code == 404
    print("Properly received 404 for invalid request_id")

    print("\n✅ PHASE 14.2 VALIDATION SUCCESSFUL!")

if __name__ == "__main__":
    test_history_api()
