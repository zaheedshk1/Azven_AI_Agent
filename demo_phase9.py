import json
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def demo_query(query):
    print(f"\n--- API POST /query ---")
    print(f"Input: {query}")
    response = client.post("/query", json={"query": query})
    print(f"Status: {response.status_code}")
    print(f"Response:")
    print(json.dumps(response.json(), indent=2))

def demo_validate(query):
    print(f"\n--- API POST /validate (Rule Engine Only) ---")
    print(f"Input: {query}")
    response = client.post("/validate", json={"query": query})
    print(f"Status: {response.status_code}")
    print(f"Response:")
    print(json.dumps(response.json(), indent=2))

print("=== PHASE 9: API LAYER DEMO ===")

# 1. Failing Validation (as requested in prompt)
demo_query("Validate corridor width 850mm residential")

# 2. Successful Validation
demo_query("Validate corridor width 1000mm, staircase 1200mm, 50 occupancy for residential as per NBC")

# 3. Rule Engine Only (No LLM)
demo_validate("Validate corridor width 850mm residential")

# 4. Health Check
print(f"\n--- API GET /health ---")
resp = client.get("/health")
print(f"Response: {resp.json()}")
