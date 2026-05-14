import pytest
from src.interior_ai.services.style_intelligence_service import StyleIntelligenceService
from src.interior_ai.ontology.style_types import InteriorStyle

def test_style_analysis_luxury():
    service = StyleIntelligenceService()
    elements = [
        {"material": "Marble", "color": "#FFFFFF", "category": "FLOORING"},
        {"material": "Brass", "color": "#D4AF37", "category": "DECOR"},
        {"type": "CHANDELIER", "category": "LIGHTING"}
    ]
    
    analysis = service.analyze_style(elements)
    assert analysis["best_match"] == InteriorStyle.LUXURY
    assert analysis["luxury_score"] > 0.6
    assert len(analysis["trace"].logic_steps) > 0

def test_style_recommendations():
    service = StyleIntelligenceService()
    recs = service.get_recommendations("LIVING_ROOM", InteriorStyle.LUXURY)
    
    assert recs["style_target"] == InteriorStyle.LUXURY
    assert "Marble" in recs["preferred_materials"]
    assert len(recs["luxury_heuristics"]) > 0
    assert "lighting" in recs
    assert "ceiling" in recs
