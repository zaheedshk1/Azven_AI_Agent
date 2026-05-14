import pytest
from src.vendor_ai.compatibility.emotional_harmony_engine import EmotionalHarmonyEngine

def test_emotional_harmony():
    engine = EmotionalHarmonyEngine()
    
    # Cozy Luxury
    products = [
        {"material": "Walnut Wood"},
        {"category": "LIGHTING", "temp": "WARM"}
    ]
    
    result = engine.calculate_emotional_harmony(products, "Cozy Luxury")
    assert result["harmony_score"] > 0.8
    assert any("Walnut and warm lighting" in l for l in result["logic"])

    # Industrial Intensity
    products_2 = [
        {"material": "Concrete Finish"},
        {"material": "Black Metal"}
    ]
    
    result_2 = engine.calculate_emotional_harmony(products_2, "Industrial")
    assert result_2["harmony_score"] > 0.9
    assert any("Concrete and metal" in l for l in result_2["logic"])
