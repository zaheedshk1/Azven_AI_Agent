import pytest
from src.interior_ai.studio.interior_studio_orchestrator import InteriorStudioOrchestrator
from src.interior_ai.ontology.style_types import InteriorStyle
from src.interior_ai.models.boq_models import BudgetTier

def test_interior_studio_orchestrator_initialization():
    orchestrator = InteriorStudioOrchestrator()
    assert orchestrator.sessions is not None
    assert orchestrator.semantics is not None
    assert orchestrator.furniture is not None

def test_start_interior_session():
    orchestrator = InteriorStudioOrchestrator()
    session = orchestrator.start_session("PROJ_ABC")
    assert session.session_id is not None
    assert session.project_id == "PROJ_ABC"
    assert session.status == "ACTIVE"

def test_analyze_studio_state():
    orchestrator = InteriorStudioOrchestrator()
    session = orchestrator.start_session("PROJ_ABC")
    
    elements = [
        {"id": "bed_1", "item_id": "bed_1", "type": "BED", "category": "FURNITURE", "material": "Wood", "clearance": 700},
        {"id": "wardrobe_1", "item_id": "wardrobe_1", "type": "WARDROBE", "category": "STORAGE", "material": "Veneer", "clearance": 500}
    ]
    rooms = [
        {"id": "BED_01", "room_id": "BED_01", "room_type": "BEDROOM", "area": 14.0, "area_sqft": 150.0, "bounds": [0, 0, 4000, 3500], "perimeter": 15000, "perimeter_ft": 50.0}
    ]
    
    analysis = orchestrator.analyze_studio_state(session.session_id, elements, rooms)
    
    assert analysis["session_id"] == session.session_id
    assert "semantic_analysis" in analysis
    assert "furniture_analysis" in analysis
    assert "style_analysis" in analysis
    assert "boq_summary" in analysis
    assert "risk_scores" in analysis
    
    # Check risk scores
    risks = analysis["risk_scores"]
    circulation_risk = next(r for r in risks if r["category"] == "Circulation")
    assert circulation_risk["status"] == "WARNING" # Because of 500mm clearance
    assert any("Tight clearance" in f for f in circulation_risk["findings"])

def test_update_session_targets():
    orchestrator = InteriorStudioOrchestrator()
    session = orchestrator.start_session("PROJ_ABC")
    
    orchestrator.update_session_targets(session.session_id, style=InteriorStyle.LUXURY, budget=BudgetTier.PREMIUM)
    
    updated_session = orchestrator.sessions.get_session(session.session_id)
    assert updated_session.target_style == InteriorStyle.LUXURY
    assert updated_session.target_budget == BudgetTier.PREMIUM

def test_studio_traceability():
    orchestrator = InteriorStudioOrchestrator()
    session = orchestrator.start_session("PROJ_ABC")
    
    orchestrator.analyze_studio_state(session.session_id, [], [])
    
    traces = orchestrator.get_session_traces(session.session_id)
    assert len(traces) > 0
    assert traces[0].operation == "STUDIO_ANALYZE"
    assert traces[0].duration_ms >= 0
