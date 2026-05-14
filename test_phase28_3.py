import requests
import json

BASE_URL = "http://localhost:8000/crm"

def test_crm_intelligence_flow():
    print("Starting Phase 28.3 CRM & Lead Intelligence Tests...")
    
    # 1. Analyze Lead
    print("\n1. Testing Lead Analysis...")
    payload = {
        "id": "L101",
        "name": "Vikram Reddy",
        "budget": 1500000,
        "category": "RESIDENTIAL_VILLA",
        "source": "REFERRAL",
        "activity_level": 0.9,
        "communication": "I need an immediate consultation for my mega villa project in Jubilee Hills."
    }
    res = requests.post(f"{BASE_URL}/lead/analyze", json=payload)
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        data = res.json()
        print(f"Lead Priority: {data['priority_profile']['status']}")
        print(f"Opportunity strategic value: {data['opportunity_score']['strategic_value']}")
        print(f"Urgency Score: {data['urgency_score']}")

    # 2. Score Lead
    print("\n2. Testing Manual Lead Scoring...")
    res = requests.post(f"{BASE_URL}/lead/score", params={"lead_id": "L102", "budget": 600000, "activity": 0.7})
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        print(f"Score: {res.json()['score']}, Status: {res.json()['status']}")

    # 3. Qualify Client
    print("\n3. Testing Client Qualification...")
    qual_payload = {"budget_seriousness": 0.9, "urgency_score": 0.8, "project_scale": "MEGA"}
    res = requests.post(f"{BASE_URL}/client/qualify", params={"lead_id": "L101"}, json=qual_payload)
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        print(f"Maturity: {res.json()['decision_maturity']}")

    # 4. Generate Follow-up
    print("\n4. Testing Follow-up Automation...")
    res = requests.post(f"{BASE_URL}/followup/generate", params={"lead_id": "L101", "days_inactive": 5})
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        print(f"Action: {res.json()['action_type']}, Reasoning: {res.json()['reasoning']}")

    # 5. Summarize Conversation
    print("\n5. Testing Conversation Summarization...")
    transcript = "Client expressed high interest in premium Italian fixtures. Concerned about the lead time for custom cabinetry."
    res = requests.post(f"{BASE_URL}/conversation/summarize", params={"lead_id": "L101"}, json=transcript)
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        print(f"Key Points: {res.json()['key_points']}")

    # 6. Sales Prediction
    print("\n6. Testing Sales Prediction...")
    res = requests.get(f"{BASE_URL}/sales/predict", params={"lead_id": "L101", "stage": "PROPOSAL"})
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        print(f"Estimated Conversion: {res.json()['estimated_conversion_date']}")

    # 7. Pipeline Analysis
    print("\n7. Testing Pipeline Analysis...")
    res = requests.get(f"{BASE_URL}/pipeline/analyze")
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        print(f"Pipeline Value: {res.json()['pipeline_value']}")

    print("\nPhase 28.3 CRM & Lead Intelligence Tests Complete.")

if __name__ == "__main__":
    test_crm_intelligence_flow()
