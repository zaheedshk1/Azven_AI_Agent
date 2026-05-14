import pytest
from src.client_ai.spatial.engine.lifestyle_zoning_engine import LifestyleZoningEngine

def test_lifestyle_zoning():
    engine = LifestyleZoningEngine()
    profile = {"privacy_preference": "HIGH"}
    intents = ["SOCIAL_GATHERING", "REMOTE_WORK"]
    
    plan = engine.infer_zoning(profile, intents)
    
    assert "SOCIAL" in plan.zones
    assert "WORK" in plan.zones
    assert any(s["method"] == "CORRIDOR_BUFFER" for s in plan.separation_requirements)
    assert any(s["method"] == "ACOUSTIC_SEPARATION" for s in plan.separation_requirements)

def test_zoning_hierarchy():
    engine = LifestyleZoningEngine()
    plan = engine.infer_zoning({}, ["SOCIAL"])
    assert "SOCIAL" in plan.hierarchy
    assert plan.hierarchy.index("PUBLIC") < plan.hierarchy.index("SOCIAL")
