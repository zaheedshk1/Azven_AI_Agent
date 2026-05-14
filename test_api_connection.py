import requests
import json

url = "http://localhost:8000/project/validate"
payload = {
    "context": {
        "project_name": "Test Project",
        "building_type": "residential",
        "jurisdiction": "NBC"
    },
    "items": ["corridor width 850mm"]
}

try:
    response = requests.post(url, json=payload)
    print(json.dumps(response.json(), indent=2))
except Exception as e:
    print(f"Error: {e}")
