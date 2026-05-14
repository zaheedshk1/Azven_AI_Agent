import pytest
from src.interior_ai.visualization.render_guidance_engine import RenderGuidanceEngine

def test_render_guidance():
    engine = RenderGuidanceEngine()
    elements = [{"type": "Sofa", "id": "S1"}]
    guidance = engine.generate_guidance(elements, "LIVING_ROOM")
    assert len(guidance.suggested_camera_views) >= 2
    assert any("Sofa" in f for f in guidance.focal_elements)
    assert len(guidance.storytelling_sequence) > 0
