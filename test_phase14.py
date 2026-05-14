import json
import os
import requests
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_phase14_validation():
    print("=== PHASE 14: PRODUCTION HARDENING VALIDATION ===")
    
    # 1. Clear previous logs for clean test
    log_file = os.path.join("backend", "logs", "validation_log.json")
    if os.path.exists(log_file):
        os.remove(log_file)
        print(f"Cleared existing log file: {log_file}")

    payload = {
        "context": {
            "project_name": "Phase 14 Test Project",
            "building_type": "residential",
            "jurisdiction": "NBC",
            "occupancy": 120
        },
        "items": ["corridor width 950mm"]
    }

    print(f"\nSending validation request...")
    print(f"Input: Corridor Width = 950, Occupancy = 120")
    
    response = client.post("/project/validate", json=payload)
    
    assert response.status_code == 200
    data = response.json()
    
    print("\nAPI Response:")
    print(json.dumps(data, indent=2))
    
    assert data["success"] is True
    result = data["data"]["results"][0]
    
    print(f"\nVerdict: {result['verdict']}")
    print(f"Recommendation: {result['recommendation']}")
    
    assert result["verdict"] == "FAIL"
    assert "1200" in result["recommendation"]
    
    # 2. Verify Log File
    print("\nChecking log file...")
    assert os.path.exists(log_file)
    
    with open(log_file, "r") as f:
        logs = json.load(f)
        
    last_log = logs[-1]
    print("\nLast Log Entry:")
    print(json.dumps(last_log, indent=2))
    
    assert "request_id" in last_log
    assert last_log["project_name"] == "Phase 14 Test Project"
    assert last_log["input"]["corridor_width"] == 950
    assert last_log["input"]["occupancy"] == 120
    assert last_log["output"]["verdict"] == "FAIL"
    assert "1200" in last_log["output"]["recommendation"]
    
    print("\n✅ PHASE 14 VALIDATION SUCCESSFUL!")
    print("✔ Request ID exists")
    print("✔ corridor_width is 950 (NOT N/A)")
    print("✔ Log structure is correct")

if __name__ == "__main__":
    test_phase14_validation()
