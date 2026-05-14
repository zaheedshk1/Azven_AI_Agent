import pytest
from src.interior_ai.visualization.visualization_orchestrator import InteriorVisualizationOrchestrator
from src.interior_ai.reports.presentation_generator import PresentationGenerator

def test_presentation_orchestration():
    orchestrator = InteriorVisualizationOrchestrator()
    elements = [{"material": "Marble", "type": "Statuary"}, {"material": "Brass", "category": "ACCENT"}]
    analysis = orchestrator.analyze_presentation("LIVING_ROOM", "LUXURY", elements)
    
    assert "moodboard" in analysis
    assert "luxury_report" in analysis
    assert len(orchestrator.traces) > 0

def test_presentation_generation():
    orchestrator = InteriorVisualizationOrchestrator()
    generator = PresentationGenerator()
    elements = [{"material": "Marble"}, {"material": "Veneer"}]
    analysis = orchestrator.analyze_presentation("BEDROOM", "LUXURY", elements)
    analysis["room_type"] = "BEDROOM"
    
    summary = generator.generate_summary("PROJ_X", analysis)
    assert summary.project_id == "PROJ_X"
    assert len(summary.room_summaries) == 1
    assert "Marble" in summary.material_palette[0]
