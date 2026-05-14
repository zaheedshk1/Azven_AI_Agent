import requests
import json

BASE_URL = "http://localhost:8000/business/semantic"

def test_business_semantic_flow():
    print("Starting Phase 28.1 Marketing Semantic Foundation Tests...")
    
    # 1. Analyze Context
    print("\n1. Testing Business Context Analysis...")
    payload = {
        "id": "L1",
        "name": "Arjun Sharma",
        "budget": 1200000,
        "category": "RESIDENTIAL_VILLA",
        "source": "INSTAGRAM",
        "stage": "QUALIFICATION",
        "communication": "I want a high-end luxury villa design. What is the estimated cost and time?"
    }
    res = requests.post(f"{BASE_URL}/analyze", json=payload)
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        data = res.json()
        print(f"Lead Priority: {data['lead']['priority']}")
        print(f"Client Tier: {data['persona']['tier']}")
        print(f"Intent: {data['intent']}")
        print(f"Trace Actions: {data['trace']['action']}")

    # 2. Lead Classification
    print("\n2. Testing Lead Classification...")
    lead_payload = {"budget": 50000, "category": "RENOVATION", "last_contact_days": 20}
    res = requests.post(f"{BASE_URL}/lead/classify", json=lead_payload)
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        data = res.json()
        print(f"Priority: {data['priority']}")
        print(f"Temperature: {data['temperature']}")

    # 3. CRM Stage Analysis
    print("\n3. Testing CRM Stage Analysis...")
    res = requests.get(f"{BASE_URL}/crm/stage", params={"stage": "NEGOTIATION"})
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        print(f"Focus: {res.json()['focus']}")

    # 4. Proposal Semantic Analysis
    print("\n4. Testing Proposal Semantic Analysis...")
    res = requests.get(f"{BASE_URL}/proposal/semantic", params={"category": "COMMERCIAL_OFFICE", "tier": "PREMIUM"})
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        print(f"Proposal Type: {res.json()['proposal_type']}")
        print(f"Structure: {res.json()['structure']}")

    # 5. Brand Positioning Analysis
    print("\n5. Testing Brand Positioning Analysis...")
    res = requests.get(f"{BASE_URL}/brand/analyze", params={"tier": "LUXURY"})
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        print(f"Brand Voice: {res.json()['brand_voice']}")

    # 6. Ontology Retrieval
    print("\n6. Testing Ontology Retrieval...")
    res = requests.get(f"{BASE_URL}/ontology")
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        print(f"Channels: {res.json()['channels']}")

    print("\nPhase 28.1 Marketing Semantic Foundation Tests Complete.")

if __name__ == "__main__":
    test_business_semantic_flow()
