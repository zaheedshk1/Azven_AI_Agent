import pytest
from src.vendor_ai.recommendation.procurement_score_engine import ProcurementScoreEngine

def test_procurement_scoring():
    engine = ProcurementScoreEngine()
    
    product = {
        "id": "PROD_1",
        "styles": ["MODERN_LUXURY"],
        "pricing_tier": "PREMIUM",
        "durability_rating": 0.9,
        "maintenance_difficulty": 0.2,
        "sustainability_score": 0.8
    }
    
    context = {
        "style": "MODERN_LUXURY",
        "budget_tier": "LUXURY"
    }
    
    result = engine.calculate_procurement_score(product, context)
    
    assert result["final_score"] > 0.8
    assert result["breakdown"]["style_score"] == 0.95
    assert result["breakdown"]["budget_score"] == 0.8
    assert result["recommendation_confidence"] == 0.92
    assert "trace" in result
