import pytest
from src.client_ai.spatial.services.spatial_requirement_service import spatial_requirement_service

def test_analyze_spatial_needs_smoke():
    client_intelligence = {
        "profile": {
            "family": {"total_count": 4, "has_elderly": True},
            "privacy_preference": "HIGH"
        },
        "intent": {
            "primary_intent": "LUXURY_LIVING",
            "secondary_intents": ["SOCIAL", "PRODUCTIVITY"]
        },
        "activities": {
            "activities": ["COOKING_INTENSIVE", "REMOTE_WORK", "SOCIAL_GATHERING"]
        }
    }
    
    result = spatial_requirement_service.analyze_spatial_needs(client_intelligence)
    
    assert "mapped_rooms" in result
    assert "room_requirements" in result
    assert "adjacencies" in result
    assert "zoning_plan" in result
    assert "circulation" in result
    assert "accessibility_constraints" in result
    assert "transition_spaces" in result
    assert "workflows" in result
    assert "traces" in result
    
    # Verify content
    assert "KITCHEN" in result["mapped_rooms"]
    assert any(r["room_type"] == "OFFICE" for r in result["room_requirements"])
    assert result["zoning_plan"]["hierarchy"][0] == "PUBLIC"
    assert result["circulation"]["type"] == "LAYERED"
    assert "WHEELCHAIR_ACCESS" in result["accessibility_constraints"]
    
    # Verify transitions
    assert any(t["type"] == "FOYER" for t in result["transition_spaces"])
    assert any(t["type"] == "CORRIDOR" for t in result["transition_spaces"])
    
    # Verify workflows
    assert any(w["name"] == "KITCHEN_TRIANGLE" for w in result["workflows"])
    assert any(w["name"] == "GUEST_FLOW" for w in result["workflows"])
    
    # Verify traces
    assert len(result["traces"]) >= 5
    assert any(t["decision_type"] == "WORKFLOW" for t in result["traces"])
    assert any(t["decision_type"] == "TRANSITION" for t in result["traces"])

def test_zoning_engine():
    profile = {"privacy_preference": "HIGH"}
    intents = ["SOCIAL", "PRODUCTIVITY"]
    plan = spatial_requirement_service.zoning_engine.infer_zoning(profile, intents)
    
    assert "SOCIAL" in plan.zones
    assert "WORK" in plan.zones
    assert any(s["method"] == "ACOUSTIC_SEPARATION" for s in plan.separation_requirements)

def test_sizing_engine():
    profile = {"family": {"total_count": 5}}
    intents = ["SOCIAL"]
    reqs = spatial_requirement_service.sizing_engine.calculate_sizes(profile, intents)
    
    living_room = next(r for r in reqs if r.room_type == "LIVING_ROOM")
    assert living_room.recommended_area_sqm > 20.0
