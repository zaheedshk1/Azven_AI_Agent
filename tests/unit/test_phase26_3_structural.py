import pytest
from src.vendor_ai.compatibility.structural_compatibility_engine import StructuralCompatibilityEngine

def test_structural_compatibility():
    engine = StructuralCompatibilityEngine()
    
    # Weight Violation
    product = {"id": "P1", "weight_kg": 1000}
    context = {"support_capacity_kg": 500}
    
    result = engine.check_structural_compatibility(product, context)
    assert result["is_safe"] is False
    assert result["risk_level"] == "CRITICAL"
    assert any("exceeds support capacity" in l for l in result["logic"])

    # False Ceiling Risk
    product_2 = {"id": "P2", "mount_type": "CEILING", "has_specialized_mount": False}
    context_2 = {"ceiling_type": "FALSE_CEILING", "support_capacity_kg": 2000}
    
    result_2 = engine.check_structural_compatibility(product_2, context_2)
    assert result_2["is_safe"] is True
    assert result_2["risk_level"] == "HIGH"
    assert any("requires specialized support" in l for l in result_2["logic"])
