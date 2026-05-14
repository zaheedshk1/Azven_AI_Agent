import pytest
from src.client_ai.recommendation.services.recommendation_service import ClientRecommendationOrchestrator
from src.client_ai.recommendation.models.recommendation_models import RecommendationPriority

def test_recommendation_orchestrator_bundle():
    orchestrator = ClientRecommendationOrchestrator()
    client_data = {
        "client_id": "test_client",
        "lifestyle": ["work_from_home", "social"],
        "family_structure": {"has_kids": True},
        "budget_tier": "PREMIUM",
        "mood_intent": "CALM"
    }
    spatial_data = {
        "rooms": ["Living", "Master", "Office"],
        "corridors": [{"length": 4000, "width": 1000}],
        "open_layout": True
    }
    
    bundle = orchestrator.generate_bundle(client_data, spatial_data)
    assert bundle.client_id == "test_client"
    assert len(bundle.recommendations) > 0
    
    # Check for specific recommendations
    titles = [r.title for r in bundle.recommendations]
    assert "Acoustic Office Zoning" in titles
    assert "Supervised Play Zone" in titles
    assert "Reduce Dead Corridors" in titles
    
    # Check for scores
    assert bundle.scores.overall_usability > 0.5
    assert bundle.scores.spatial_efficiency > 0.5

def test_recommendation_conflicts():
    orchestrator = ClientRecommendationOrchestrator()
    client_data = {
        "budget_tier": "ECONOMY",
        "lifestyle": ["work_from_home"]
    }
    spatial_data = {
        "corridors": []
    }
    
    bundle = orchestrator.generate_bundle(client_data, spatial_data)
    assert len(bundle.conflicts) > 0
    assert any("budget" in c.description.lower() for c in bundle.conflicts)
