import pytest
from src.interior_ai.visualization.moodboard_engine import MoodboardEngine
from src.interior_ai.ontology.style_types import InteriorStyle

def test_generate_moodboard():
    engine = MoodboardEngine()
    mb = engine.generate_moodboard(InteriorStyle.LUXURY)
    assert "Luxury" in mb.title
    assert len(mb.primary_palette) >= 2
    assert "Marble" in mb.material_tags[0]
