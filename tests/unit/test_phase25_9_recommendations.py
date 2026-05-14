import pytest
from src.client_ai.services.questionnaire_service import questionnaire_service
from src.client_ai.recommendation.services.recommendation_service import ClientRecommendationOrchestrator
from src.client_ai.models.questionnaire_models import Answer
from src.client_ai.services.client_semantic_service import client_semantic_service
from src.client_ai.emotional.models.emotional_models import MoodType

def test_recommendation_console_data():
    """Verifies that the backend provides sufficient data for the ClientRecommendationConsole."""
    # 1. Build a profile that should trigger a conflict
    answers = {
        "BASIC_1": 2,
        "BUDGET_1": ["Ceramic Tile"], # Economy materials
        "LIFESTYLE_1": "FREQUENTLY",  # Social need
        "STORAGE_1": True             # High storage demand
    }
    
    profile_data = client_semantic_service.analyze_client(answers)
    profile = profile_data["profile"]
    
    # Explicitly set signals for conflict
    profile["budget_tier"] = "ECONOMY"
    profile["mood_intent"] = MoodType.LUXURIOUS # Conflict: Luxurious mood with Economy budget
    
    rec_orchestrator = ClientRecommendationOrchestrator()
    bundle = rec_orchestrator.generate_bundle(profile, {"rooms": []})
    
    # Check for fields used in ClientRecommendationConsole.jsx
    assert bundle.recommendations is not None
    assert len(bundle.recommendations) > 0
    
    # Verify recommendation structure
    rec = bundle.recommendations[0]
    assert hasattr(rec, 'title')
    assert hasattr(rec, 'description')
    assert hasattr(rec, 'priority')
    assert hasattr(rec, 'reasoning')
    assert hasattr(rec, 'impact_score')
    
    # Verify conflicts
    assert bundle.conflicts is not None
    # With LUXURY lifestyle and low budget, there should be a conflict
    assert len(bundle.conflicts) > 0
    assert hasattr(bundle.conflicts[0], 'description')
    assert hasattr(bundle.conflicts[0], 'resolution_strategy')
