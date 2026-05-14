import pytest
from src.vendor_ai.compatibility.material_compatibility_engine import MaterialCompatibilityEngine

def test_material_compatibility():
    engine = MaterialCompatibilityEngine()
    
    # Wood + Moisture Conflict
    mat_a = {"name": "Oak Wood", "id": "W1"}
    mat_b = {"name": "Water", "environment": "HIGH_MOISTURE", "id": "M1"}
    
    result = engine.check_material_compatibility(mat_a, mat_b)
    assert result["is_compatible"] is False
    assert any("poor moisture resistance" in l for l in result["logic"])

    # Stone + Weight Conflict
    mat_c = {"name": "Heavy Marble", "weight": 2000, "id": "S1"}
    mat_d = {"name": "Light Partition", "weight_limit": 500, "id": "P1"}
    
    result_2 = engine.check_material_compatibility(mat_c, mat_d)
    assert result_2["is_compatible"] is False
    assert any("exceeds support weight limits" in l for l in result_2["logic"])
