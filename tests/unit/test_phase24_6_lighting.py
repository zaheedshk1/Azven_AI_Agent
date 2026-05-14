import pytest
from src.interior_ai.visualization.lighting_scene_engine import LightingSceneEngine

def test_lighting_scenes():
    engine = LightingSceneEngine()
    scenes = engine.generate_lighting_scenes("LIVING_ROOM", "LUXURY")
    assert len(scenes) >= 3
    assert any(s.scene_name == "Luxury Gala" for s in scenes)
    assert any(s.cove_usage for s in scenes)

def test_lighting_hierarchy():
    engine = LightingSceneEngine()
    h = engine.get_lighting_hierarchy("LIVING_ROOM")
    assert "Ambient" in h[0]
    assert any("TV Wall" in item for item in h)
