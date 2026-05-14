import pytest
from src.vendor_ai.recommendation.substitution_engine import SubstitutionEngine

def test_substitution_engine():
    engine = SubstitutionEngine()
    
    # Cost optimization
    product = {"name": "Italian Marble Flooring", "id": "P1"}
    result = engine.find_substitutions(product, "COST_OPTIMIZATION")
    
    assert len(result["substitutions"]) > 0
    assert "Indian Statuario Marble" in [s["name"] for s in result["substitutions"]]
    assert result["trace"].action == "SUBSTITUTION_ANALYSIS"

    # Feasibility
    product_2 = {"name": "Imported Sofa", "id": "P2", "lead_time_days": 45}
    result_2 = engine.find_substitutions(product_2, "PROCUREMENT_FEASIBILITY")
    
    assert len(result_2["substitutions"]) > 0
    assert "Local Alternative" in result_2["substitutions"][0]["name"]
