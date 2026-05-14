import pytest
from src.interior_ai.recommendations.luxury_advisor import LuxuryAdvisor
from src.interior_ai.recommendations.circulation_advisor import CirculationAdvisor
from src.interior_ai.recommendations.budget_advisor import BudgetAdvisor
from src.interior_ai.recommendations.mood_advisor import MoodAdvisor
from src.interior_ai.recommendations.style_advisor import StyleAdvisor
from src.interior_ai.models.boq_models import BudgetTier
from src.interior_ai.ontology.style_types import InteriorStyle
from .test_phase24_8_helpers import create_mock_room_state

def test_luxury_advisor():
    advisor = LuxuryAdvisor()
    room = create_mock_room_state(materials=["PAINT"])
    recs = advisor.generate_recommendations(room, BudgetTier.PREMIUM)
    assert any("Focal" in r.title for r in recs)
    assert any("Cove" in r.title for r in recs)

def test_circulation_advisor():
    advisor = CirculationAdvisor()
    room = create_mock_room_state()
    room.metadata["min_path_width_mm"] = 700
    recs = advisor.generate_recommendations(room)
    assert any("Width" in r.title for r in recs)

def test_budget_advisor():
    advisor = BudgetAdvisor()
    room = create_mock_room_state(materials=["SOLID_WOOD"])
    recs = advisor.generate_recommendations(room, BudgetTier.PREMIUM)
    assert any("Wood" in r.title for r in recs)

def test_mood_advisor():
    advisor = MoodAdvisor()
    room = create_mock_room_state()
    room.metadata["target_mood"] = "RELAXING"
    room.metadata["colors"] = ["RED", "NEON"]
    recs = advisor.generate_recommendations(room)
    assert any("Color" in r.title for r in recs)

def test_style_advisor():
    advisor = StyleAdvisor()
    room = create_mock_room_state()
    room.layout.items[0].metadata["style"] = InteriorStyle.INDUSTRIAL
    room.layout.style = InteriorStyle.MINIMALIST
    recs = advisor.generate_recommendations(room)
    assert any("Style" in r.title for r in recs)
