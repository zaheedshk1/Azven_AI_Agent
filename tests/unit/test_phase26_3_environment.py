import pytest
from src.vendor_ai.compatibility.environmental_compatibility_engine import EnvironmentalCompatibilityEngine

def test_environmental_compatibility():
    engine = EnvironmentalCompatibilityEngine()
    
    # Non-waterproof in Wet Area
    product = {"id": "P1", "is_waterproof": False, "name": "Standard Sofa"}
    environment = {"type": "WET_AREA", "id": "E1"}
    
    result = engine.check_environmental_compatibility(product, environment)
    assert result["is_suitable"] is False
    assert result["suitability_score"] < 0.2
    assert any("Environmental Mismatch" in l for l in result["logic"])

    # High sunlight, non-UV resistant
    product_2 = {"id": "P2", "uv_resistant": False, "name": "Plastic Chair"}
    environment_2 = {"high_sunlight": True, "id": "E2"}
    
    result_2 = engine.check_environmental_compatibility(product_2, environment_2)
    assert result_2["suitability_score"] < 0.7
    assert any("UV Risk" in l for l in result_2["logic"])
