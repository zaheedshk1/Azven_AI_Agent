import pytest
from src.interior_ai.studio.interior_studio_orchestrator import InteriorStudioOrchestrator
from src.interior_ai.ontology.style_types import InteriorStyle
from src.interior_ai.models.boq_models import BudgetTier

def test_studio_analysis_integration():
    orchestrator = InteriorStudioOrchestrator()
    session = orchestrator.start_session("PROJ_99")
    session_id = session.session_id
    
    elements = [
        {"element_id": "BED_1", "metadata": {"material": "WOOD", "color": "BROWN"}}
    ]
    rooms = [
        {"id": "ROOM_1", "area_sqm": 20.0, "room_type": "BEDROOM"}
    ]
    
    result = orchestrator.analyze_studio_state(session_id, elements, rooms)
    
    assert "design_scores" in result
    assert "luxury_score" in result["design_scores"]
    assert "recommendations" in result
    assert len(result["recommendations"]) >= 0
    assert "boq_summary" in result
    assert "risk_scores" in result
