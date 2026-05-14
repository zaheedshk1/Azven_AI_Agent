import pytest
from src.client_ai.requirements.services.requirement_service import requirement_service

def test_full_requirement_analysis():
    client_data = {
        "profile": {
            "category": "LUXURY_CLIENT",
            "family": {"total_count": 5, "has_elderly": True},
            "lifestyle": ["SOCIAL"],
            "privacy_preference": "HIGH"
        },
        "onboarding": {
            "answers": {
                "LIFESTYLE_1": "FREQUENTLY",
                "BUDGET_1": ["Italian Marble"]
            }
        },
        "statements": [
            "I want calm and peaceful interiors.",
            "I need lots of storage."
        ],
        "budget_category": "LOW" # Contradiction with LUXURY_CLIENT
    }
    
    result = requirement_service.analyze_requirements(client_data)
    
    # 1. Intent
    assert result["intent"]["primary_intent"] == "LUXURY"
    assert "SOCIAL" in result["intent"]["secondary_intents"]
    
    # 2. Emotional
    assert any("CALM" in str(e["impact"]) for e in result["emotional_mapping"])
    
    # 3. Requirements
    reqs = result["requirements"]
    assert any(r["subtype"] == "BEDROOM_COUNT" for r in reqs)
    assert any(r["subtype"] == "ACCESSIBLE_BEDROOM" for r in reqs)
    assert any(r["subtype"] == "PRIVATE_BUFFERING" for r in reqs)
    
    # 4. Conflicts
    conflicts = result["conflicts"]
    assert any(c["type"] == "BUDGET_INTENT_CONFLICT" for c in conflicts)
    
    # 5. Traces
    assert len(result["traces"]) > 0

def test_intent_classification():
    data = {
        "profile": {"lifestyle": ["WELLNESS"]},
        "onboarding": {"answers": {"WORK_1": True}}
    }
    intent = requirement_service.intent_classifier.classify_intent(data["profile"], data["onboarding"])
    assert intent.primary_intent in ["WELLNESS", "PRODUCTIVITY"]

def test_emotional_mapping():
    res = requirement_service.emotional_mapper.map_emotion("Make it energetic and vibrant")
    assert "ENERGIZING" in res
    assert res["ENERGIZING"]["palette"] == "Vibrant/Contrasting"
