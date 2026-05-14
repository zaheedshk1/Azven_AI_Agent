import pytest
from src.interior_ai.visualization.storytelling_engine import StorytellingEngine

def test_storytelling():
    engine = StorytellingEngine()
    elements = [{"material": "Veneer"}, {"type": "Cove Light", "category": "LIGHTING"}]
    story = engine.generate_story("BEDROOM", "LUXURY", elements)
    assert len(story.narrative_points) >= 2
    assert "veneer" in story.narrative_points[1].lower()
    assert "luxury" in story.design_intent.lower()
