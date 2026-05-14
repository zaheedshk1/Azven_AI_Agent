import requests
import json

def test_validation_infrastructure():
    base_url = "http://localhost:8000/validation"
    
    print("\n--- Testing Phase 29.1 Validation Infrastructure ---")
    
    # 1. Dataset Ingestion
    print("Testing Dataset Ingestion...")
    dataset_payload = {
        "project_type": "Residential Villa",
        "domain": "GEOMETRY",
        "expected": {"room_count": 5, "total_area": 2500}
    }
    res = requests.post(f"{base_url}/dataset/ingest", json=dataset_payload)
    assert res.status_code == 200
    dataset = res.json()
    dataset_id = dataset["dataset_id"]
    print(f"✔ Dataset Ingested: {dataset_id}")

    # 2. Session Creation
    print("Testing Session Creation...")
    res = requests.post(f"{base_url}/session/create?dataset_id={dataset_id}&domain=GEOMETRY")
    assert res.status_code == 200
    session = res.json()
    session_id = session["id"]
    print(f"✔ Session Created: {session_id}")

    # 3. Execution
    print("Testing Validation Execution...")
    exec_payload = {"geometry_data": {"walls": 20, "rooms": 5}}
    res = requests.post(f"{base_url}/execute?session_id={session_id}", json=exec_payload)
    assert res.status_code == 200
    results = res.json()
    assert results["status"] == "VALIDATED"
    print("✔ Validation Execution OK")

    # 4. Scoring
    print("Testing Confidence Scoring...")
    score_payload = {"accuracy": 95.0, "consistency": 90.0, "reliability": 98.0}
    res = requests.post(f"{base_url}/score", json=score_payload)
    assert res.status_code == 200
    score = res.json()
    assert score["score"] > 90
    print(f"✔ Confidence Score: {score['score']} ({score['validation_grade']})")

    # 5. Failure Logging
    print("Testing Failure Logging...")
    fail_params = {
        "failure_type": "PARSING_ERROR",
        "description": "Failed to parse IFC file",
        "impact": "HIGH",
        "severity": "CRITICAL",
        "trace_id": "T_123"
    }
    res = requests.post(f"{base_url}/failures", params=fail_params)
    assert res.status_code == 200
    print("✔ Failure Logged OK")

    # 6. Regression Check
    print("Testing Regression Check...")
    reg_payload = [{"failure_type": "CONSISTENCY", "description": "Output drift", "impact": "LOW", "severity": "MODERATE", "trace_id": "T_456"}]
    res = requests.post(f"{base_url}/regression/check?prev_score=95.0&curr_score=88.0", json=reg_payload)
    assert res.status_code == 200
    reg = res.json()
    assert reg["is_regression"] is True
    print("✔ Regression Detection OK")

    # 7. Consensus
    print("Testing Consensus Engine...")
    consensus_payload = {"Compliance": "VALID", "Builder": "CONFLICT", "Procurement": "VALID"}
    res = requests.post(f"{base_url}/consensus", json=consensus_payload)
    assert res.status_code == 200
    consensus = res.json()
    assert "consensus_score" in consensus
    print(f"✔ Consensus Score: {consensus['consensus_score']}")

    # 8. Metrics
    print("Testing Metrics...")
    res = requests.get(f"{base_url}/metrics")
    assert res.status_code == 200
    print("✔ Metrics OK")

    print("\nPhase 29.1 Validation Infrastructure Foundation Complete")

if __name__ == "__main__":
    try:
        test_validation_infrastructure()
    except Exception as e:
        print(f"\nValidation Failed: {e}")
