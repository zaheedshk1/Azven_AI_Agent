import pytest
from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)

def test_recommendation_analyze_api():
    payload = {
        "session_id": "API_REC_1",
        "geometry": {
            "openings": [{"id": "D1", "type": "DOOR", "clear_width": 750}]
        },
        "topology": [
            {"id": "LIVING_ROOM", "type": "ROOM", "width": 2500, "area": 25.0},
            {"id": "TOILET_1", "type": "ROOM", "width": 1200, "area": 1.44}
        ],
        "compliance_report": {
            "session_id": "API_REC_1",
            "overall_risk_score": 0.5,
            "active_violations": [
                {
                    "violation_id": "V1", "session_id": "API_REC_1", "rule_id": "corridor_width",
                    "severity": "MEDIUM", "message": "Narrow", "affected_elements": ["C1"],
                    "measured_value": 900, "required_value": 1000, "citation": "NBC",
                    "recommendation": "Widen"
                }
            ],
            "room_risk_scores": []
        }
    }
    
    response = client.post("/recommendations/analyze", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert len(data["data"]["recommendations"]) > 0
    # Should detect accessibility (door), layout (proportions), zoning (toilet alone), and compliance (mock)
    recs = data["data"]["recommendations"]
    categories = [r["category"] for r in recs]
    assert "ACCESSIBILITY" in categories
    assert "LAYOUT" in categories
    assert "COMPLIANCE" in categories
