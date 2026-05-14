import requests
import json

def test_business_multi_agent():
    base_url = "http://localhost:8000/business/multi-agent"
    session_id = "TEST_SESSION_28_10"
    
    print("\n--- Testing Business Multi-Agent Coordination ---")
    
    # 1. Orchestrate
    print("Testing Orchestrate...")
    payload = {"crm_stage": "PROPOSAL", "project_category": "RESIDENTIAL_VILLA"}
    res = requests.post(f"{base_url}/orchestrate?session_id={session_id}", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["session_id"] == session_id
    assert "master_trace" in data
    print("✔ Orchestrate OK")

    # 2. Revenue Optimization
    print("Testing Revenue Optimization...")
    payload = {"current_revenue": 10000000}
    res = requests.post(f"{base_url}/revenue/optimize", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert "optimized_revenue_forecast" in data
    print("✔ Revenue Optimization OK")

    # 3. Consensus
    print("Testing Consensus...")
    payload = ["CRM", "Marketing", "Proposal"]
    res = requests.post(f"{base_url}/consensus?topic=EXPAND_LUXURY", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert data["consensus_reached"] is True
    print("✔ Consensus OK")

    # 4. Executive Reasoning
    print("Testing Executive Reasoning...")
    payload = [{"action": "OPTIMIZE_CAMPAIGNS", "result": "ROI_UP"}]
    res = requests.post(f"{base_url}/executive/reasoning", json=payload)
    assert res.status_code == 200
    data = res.json()
    assert "executive_summary" in data
    print("✔ Executive Reasoning OK")

    # 5. Client Adaptation
    print("Testing Client Adaptation...")
    res = requests.get(f"{base_url}/client/adapt/CLIENT_123?responsiveness=HIGH")
    assert res.status_code == 200
    data = res.json()
    assert data["adaptation_strategy"] == "ACCELERATED_ENGAGEMENT"
    print("✔ Client Adaptation OK")

    print("\nPhase 28.10 Business Multi-Agent Coordination Validation Complete")

if __name__ == "__main__":
    try:
        test_business_multi_agent()
    except Exception as e:
        print(f"\nValidation Failed: {e}")
