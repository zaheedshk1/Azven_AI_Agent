import pytest
from src.client_ai.spatial.engine.lifestyle_zoning_engine import LifestyleZoningEngine

def test_privacy_zoning():
    engine = LifestyleZoningEngine()
    
    # High privacy
    plan_high = engine.infer_zoning({"privacy_preference": "HIGH"}, [])
    assert any(s["intensity"] == "MAXIMUM" for s in plan_high.separation_requirements)
    
    # Moderate privacy
    plan_mod = engine.infer_zoning({"privacy_preference": "MODERATE"}, [])
    assert not any(s["method"] == "CORRIDOR_BUFFER" for s in plan_mod.separation_requirements)
