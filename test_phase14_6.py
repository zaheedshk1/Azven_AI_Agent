import json
import os
import shutil
from fastapi.testclient import TestClient
from src.api.main import app
from config.settings import LOG_DIR, DB_PATH

client = TestClient(app)

def test_production_readiness():
    print("=== PHASE 14.6: OPTIMIZATION & PRODUCTION READINESS VALIDATION ===")
    
    # 1. Test upgraded /health endpoint
    print("\nTesting upgraded /health endpoint...")
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert data["data"]["status"] == "ok"
    assert data["data"]["database"] == "connected"
    assert data["data"]["logging"] == "active"
    assert "validation" in data["data"]["agents"]
    assert data["data"]["version"] == "v1"
    print("✔ Health diagnostics verified.")
    print(f"Health Data: {json.dumps(data['data'], indent=2)}")

    # 2. Test Safe File Handling (Auto-recovery of missing logs)
    print("\nTesting safe file handling (log recovery)...")
    if os.path.exists(LOG_DIR):
        shutil.rmtree(LOG_DIR)
        print(f"Deleted log directory: {LOG_DIR}")
    
    # Trigger an action that logs
    payload = {
        "context": {
            "project_name": "Readiness Test Project",
            "building_type": "residential",
            "jurisdiction": "NBC",
            "occupancy": 100
        },
        "items": ["corridor width 1000mm"]
    }
    client.post("/project/validate", json=payload)
    
    assert os.path.exists(LOG_DIR)
    print("✔ Log directory auto-recovered successfully.")

    # 3. Test Agent Execution Stability
    print("\nTesting agent execution stability...")
    response = client.get("/history?project_name=Readiness Test Project")
    assert response.status_code == 200
    assert response.json()["success"] is True
    print("✔ Agent routing still functional.")

    # 4. Verify startup reliability (simulated by calling startup event)
    print("\nVerifying startup initialization...")
    # This is implicitly tested by the fact that the client works, 
    # but we can check if DB exists
    assert os.path.exists(DB_PATH)
    print("✔ Database availability verified.")

    print("\n✅ PHASE 14.6 VALIDATION SUCCESSFUL!")

if __name__ == "__main__":
    test_production_readiness()
