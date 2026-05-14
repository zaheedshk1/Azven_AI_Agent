import pytest
from src.vendor_ai.compatibility.conflict_detection_engine import ConflictDetectionEngine

def test_conflict_detection():
    engine = ConflictDetectionEngine()
    
    products = [
        {"name": "Luxury Sofa", "cost": 5000, "style": "CLASSIC", "durability": "HIGH"},
        {"name": "Industrial Lamp", "cost": 200, "style": "INDUSTRIAL", "durability": "LOW"}
    ]
    context = {
        "budget": 4000,
        "environment_type": "GENERAL",
        "usage_tier": "COMMERCIAL"
    }
    
    result = engine.detect_conflicts(products, context)
    
    # Budget Conflict
    assert any(c["type"] == "BUDGET" for c in result["conflicts"])
    # Style Conflict
    assert any(c["type"] == "STYLE" for c in result["conflicts"])
    # Durability Conflict
    assert any(c["type"] == "DURABILITY" for c in result["conflicts"])
    
    assert result["has_critical_conflicts"] is False # None of these are critical in this mock
