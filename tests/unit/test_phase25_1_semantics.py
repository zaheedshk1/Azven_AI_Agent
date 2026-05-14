import pytest
from src.client_ai.services.client_semantic_service import client_semantic_service

def test_full_client_analysis():
    input_data = {
        "client_id": "client_abc",
        "family": {
            "members": [
                {"id": "m1", "age_group": "ADULT", "relationship": "SPOUSE"},
                {"id": "m2", "age_group": "ELDERLY", "relationship": "PARENT"}
            ]
        },
        "is_luxury": True,
        "routines": [
            {"type": "WORK", "is_remote": True}
        ]
    }
    
    result = client_semantic_service.analyze_client(input_data)
    
    assert result["profile"]["client_id"] == "client_abc"
    assert "LUXURY" in result["profile"]["lifestyle"]
    assert "ELDERLY_CARE" in result["activities"]["activities"]
    assert "REMOTE_WORK" in result["activities"]["activities"]
    assert len(result["trace"]["classification_logic"]) > 0
    assert result["trace"]["confidence"] == 0.9

def test_api_analyze():
    # This just verifies service consistency
    data = {
        "client_id": "c_api",
        "family": {"members": []}
    }
    result = client_semantic_service.analyze_client(data)
    assert result["profile"]["client_id"] == "c_api"
