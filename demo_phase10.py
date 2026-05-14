import json
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

print("=== PHASE 10: PROJECT CONTEXT + BATCH VALIDATION DEMO ===")

payload = {
    "context": {
        "project_name": "Skyline Residency",
        "building_type": "residential",
        "jurisdiction": "NBC",
        "occupancy": 100,
        "metadata": {"location": "Mumbai"}
    },
    "items": [
        "corridor width 850mm",
        "staircase width 1000mm",
        "corridor width 1200mm",
        "staircase width 1500mm"
    ]
}

print(f"\nSubmitting batch validation for project: {payload['context']['project_name']}")
print(f"Context: {payload['context']['building_type']} building under {payload['context']['jurisdiction']}")

response = client.post("/project/validate", json=payload)

if response.status_code == 200:
    data = response.json()
    print(f"\nBatch Results for {data['project_name']}:")
    for i, result in enumerate(data['results']):
        print(f"\nItem {i+1}: {payload['items'][i]}")
        print(f"  Verdict: {result['verdict']}")
        print(f"  Explanation: {result['explanation']}")
        print(f"  Recommendation: {result['recommendation']}")
        print(f"  Citations: {', '.join(result['citations'])}")
else:
    print(f"Error: {response.status_code}")
    print(response.text)
