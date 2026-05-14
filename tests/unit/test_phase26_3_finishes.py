import pytest
from src.vendor_ai.compatibility.finish_compatibility_engine import FinishCompatibilityEngine

def test_finish_compatibility():
    engine = FinishCompatibilityEngine()
    
    # Gloss + Gloss Conflict
    fin_a = {"type": "GLOSS", "id": "F1"}
    fin_b = {"type": "GLOSS", "id": "F2"}
    
    result = engine.check_finish_compatibility(fin_a, fin_b)
    assert result["harmony_score"] < 1.0
    assert any("Excessive gloss" in l for l in result["logic"])

    # Matte + Gloss Synergy
    fin_c = {"type": "MATTE", "id": "F3"}
    fin_d = {"type": "GLOSS", "id": "F4"}
    
    result_2 = engine.check_finish_compatibility(fin_c, fin_d)
    assert result_2["harmony_score"] > 1.0
    assert any("Balanced matte and gloss" in l for l in result_2["logic"])
