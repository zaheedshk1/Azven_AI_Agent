import pytest
from src.client_ai.spatial.engine.activity_room_mapper import AccessibilityEngine

def test_accessibility_intelligence():
    engine = AccessibilityEngine()
    
    # Elderly needs
    elderly = engine.infer_accessibility_constraints({"has_elderly": True})
    assert "WHEELCHAIR_ACCESS" in elderly
    assert "LEVEL_THRESHOLD" in elderly
    
    # Kids needs
    kids = engine.infer_accessibility_constraints({"has_kids": True})
    assert "CHILD_SAFE_BALCONY" in kids
    
    # Mixed needs
    mixed = engine.infer_accessibility_constraints({"has_elderly": True, "has_kids": True})
    assert len(mixed) == 5
