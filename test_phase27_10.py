import requests
import json
import time

BASE_URL = "http://localhost:8000/builder/multi-agent"

def test_multi_agent_flow():
    print("Starting Phase 27.10 Multi-Agent Coordination Tests...")
    
    # 1. Analyze Coordination
    print("\n1. Testing Coordination Analysis...")
    payload = {
        "source_agent": "ARCHITECTURAL",
        "event_data": {
            "id": "TASK_FOUNDATION",
            "type": "DESIGN_CHANGE",
            "impact": "Structural reinforcement required"
        }
    }
    res = requests.post(f"{BASE_URL}/analyze", params={"source_agent": "ARCHITECTURAL"}, json=payload["event_data"])
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        data = res.json()
        print(f"Traces: {len(data.get('traces', []))}")
        print(f"Reasoning: {data.get('reasoning')[0]}")

    # 2. Seek Consensus
    print("\n2. Testing Consensus Engine...")
    consensus_payload = {
        "proposal": {"id": "PROP_01", "change": "Switch to premium cement"},
        "stakeholders": ["BUILDER", "BOQ", "CLIENT"]
    }
    res = requests.post(f"{BASE_URL}/consensus", json=consensus_payload)
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        data = res.json()
        print(f"Consensus Status: {data.get('status')}")
        print(f"Votes: {len(data.get('votes', {}))}")

    # 3. Resolve Conflicts
    print("\n3. Testing Conflict Resolution...")
    conflict_payload = [
        {
            "id": "CONF_01",
            "type": "TRADE_OVERLAP",
            "description": "MEP vs Civil in Zone A",
            "involved_task_ids": ["A1", "A2"],
            "severity": "HIGH",
            "resolution_strategy": "BUFFER"
        }
    ]
    res = requests.post(f"{BASE_URL}/conflicts", json=conflict_payload)
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        print(f"Resolutions: {res.json()}")

    # 4. Dashboard Live
    print("\n4. Testing Coordination Dashboard...")
    res = requests.get(f"{BASE_URL}/live")
    print(f"Status: {res.status_code}")
    if res.status_code == 200:
        data = res.json()
        print(f"Active Agents: {data.get('shared_context', {}).get('active_agents')}")
        print(f"Activity Log: {len(data.get('coordination_activity', []))}")

    print("\nPhase 27.10 Coordination Tests Complete.")

if __name__ == "__main__":
    test_multi_agent_flow()
