import json
import os
import requests
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_error_monitoring():
    print("=== PHASE 14.4: ERROR MONITORING VALIDATION ===")
    
    error_log = os.path.join("backend", "logs", "error_log.json")
    if os.path.exists(error_log):
        os.remove(error_log)
        print(f"Cleared existing error log: {error_log}")

    # 1. Trigger a backend error (e.g., invalid request_id format or something that triggers an exception)
    # Since our routes are quite safe, we might need to trigger something like a 404 or a simulated failure
    print("\nTriggering a controlled failure (GET /history/invalid-id)...")
    # This won't trigger an 'Exception' usually unless we have a bug, but let's try to trigger a 404
    response = client.get("/history/invalid-uuid-style-id")
    print(f"Response status: {response.status_code}")
    print(f"Response JSON: {json.dumps(response.json(), indent=2)}")
    
    # 2. Verify safe error response structure
    # If it was a 404 from HTTPException, it might not have our 'safe_error_response' wrapper unless caught
    # Let's check if it's our structure
    data = response.json()
    if response.status_code == 404:
        # Standard FastAPI 404 detail
        assert "detail" in data
    
    # 3. Trigger an actual exception to test 'log_error'
    # We can do this by sending a malformed request that bypasses Pydantic but fails in logic
    # Or we can temporarily inject a bug or just test the logger directly
    from backend.logs.error_logger import log_error
    print("\nTesting logger directly...")
    try:
        raise ValueError("Simulated system failure")
    except Exception as e:
        log_error(
            message=str(e),
            error_type="TEST_EXCEPTION",
            endpoint="/test",
            exception=e
        )
    
    # 4. Check error_log.json
    print("\nChecking error_log.json...")
    assert os.path.exists(error_log)
    with open(error_log, "r") as f:
        errors = json.load(f)
        
    last_error = errors[-1]
    print("\nLast Error Log Entry:")
    print(json.dumps(last_error, indent=2))
    
    assert last_error["error_type"] == "TEST_EXCEPTION"
    assert "Simulated system failure" in last_error["message"]
    assert "stack_trace" in last_error
    assert last_error["stack_trace"] != "N/A"

    print("\n✅ PHASE 14.4 VALIDATION SUCCESSFUL!")

if __name__ == "__main__":
    test_error_monitoring()
