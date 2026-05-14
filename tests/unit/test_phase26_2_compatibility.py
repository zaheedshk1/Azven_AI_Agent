import pytest
from src.vendor_ai.recommendation.compatibility_engine import CompatibilityEngine

def test_compatibility_engine():
    engine = CompatibilityEngine()
    
    # Synergy case
    product_a = {"material": "Marble", "id": "M1", "style": "MODERN_LUXURY"}
    product_b = {"material": "Brass", "id": "B1"}
    
    result = engine.check_compatibility(product_a, product_b)
    assert result["is_compatible"] is True
    assert result["compatibility_score"] > 0.9
    assert any("Marble and brass are luxury compatible" in l for l in result["trace"].logic_chain)

    # Conflict case
    product_c = {"material": "MDF", "id": "MDF1"}
    product_d = {"environment": "HIGH_MOISTURE", "id": "ENV1"}
    
    result_2 = engine.check_compatibility(product_c, product_d)
    assert result_2["is_compatible"] is False
    assert result_2["compatibility_score"] < 0.3
    assert any("MDF is not suitable" in l for l in result_2["trace"].logic_chain)

def test_style_alignment():
    engine = CompatibilityEngine()
    product = {"style_tags": ["VENEER", "MARBLE"], "id": "P1"}
    
    score, logic = engine.check_style_alignment(product, "MODERN_LUXURY")
    assert score >= 0.9
    assert "luxury materials" in logic[0]
