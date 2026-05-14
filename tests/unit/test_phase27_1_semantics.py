import pytest
from src.builder_ai.services.builder_semantic_service import BuilderSemanticService
from src.builder_ai.models.builder_models import TradeType, LaborCategory

def test_execution_ontology():
    service = BuilderSemanticService()
    ontology = service.analyze_execution_ontology()
    assert "SITE_PREP" in ontology["phases"]
    assert "CIVIL" in ontology["trades"]
    assert "tiling" in ontology["core_dependencies"]

def test_site_activity_analysis():
    service = BuilderSemanticService()
    activity_data = {"name": "Switch installation", "complexity": "MEDIUM"}
    result = service.analyze_site_activity(activity_data)
    assert result["trade"] == TradeType.ELECTRICAL
    assert LaborCategory.SKILLED in result["labor_requirements"]
    assert result["trace"]["action"] == "ACTIVITY_ANALYSIS"

def test_dependency_identification():
    service = BuilderSemanticService()
    activities = ["Tiling", "Wiring"]
    deps = service.get_dependencies(activities)
    assert len(deps) == 2
    assert "screeding" in deps[0]["prerequisites"]

def test_contractor_profiling():
    service = BuilderSemanticService()
    contractor_data = {"name": "Expert Tiles", "specialization": [TradeType.FLOORING], "experience": 10}
    result = service.profile_contractor(contractor_data)
    assert result["profile"]["name"] == "Expert Tiles"
    assert result["profile"]["experience_years"] == 10
