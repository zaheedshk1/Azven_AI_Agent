import pytest
from src.vendor_ai.workflows.procurement_workflow_engine import ProcurementWorkflowEngine
from src.vendor_ai.workflows.lead_time_forecast_engine import LeadTimeForecastEngine
from src.vendor_ai.workflows.installation_readiness_engine import InstallationReadinessEngine
from src.vendor_ai.workflows.procurement_risk_engine import ProcurementRiskEngine
from src.vendor_ai.workflows.delay_impact_engine import DelayImpactEngine
from src.vendor_ai.orchestration.workflow_orchestrator import WorkflowOrchestrator

def test_lead_time_forecast():
    engine = LeadTimeForecastEngine()
    item = {"id": "1", "category": "FURNITURE", "is_imported": True, "custom_fabrication": True}
    forecast = engine.forecast_lead_time(item)
    assert forecast.is_imported is True
    assert forecast.custom_fabrication is True
    assert forecast.total_estimated_days > 45 # Imported custom furniture should be long

def test_dependency_identification():
    engine = ProcurementWorkflowEngine()
    items = [
        {"id": "F1", "category": "FLOORING"},
        {"id": "S1", "category": "FURNITURE"}
    ]
    analysis = engine.analyze_procurement_workflow(items)
    deps = analysis["dependencies"]
    assert len(deps) == 1
    assert deps[0]["item_id"] == "S1"
    assert deps[0]["dependent_on_item_id"] == "F1"

def test_installation_readiness():
    engine = InstallationReadinessEngine()
    item = {"id": "S1", "category": "FURNITURE"}
    
    # Case 1: Not ready
    status_not_ready = {"flooring_done": False}
    report = engine.check_readiness(item, status_not_ready)
    assert report.is_ready is False
    assert "Flooring not completed" in report.blockers
    
    # Case 2: Ready
    status_ready = {"flooring_done": True}
    report = engine.check_readiness(item, status_ready)
    assert report.is_ready is True
    assert len(report.blockers) == 0

def test_delay_impact():
    engine = DelayImpactEngine()
    from src.vendor_ai.models.vendor_models import DeliveryDependency
    deps = [
        DeliveryDependency(item_id="FUR1", dependent_on_item_id="FLOOR1", dependency_type="INSTALL_AFTER")
    ]
    impact = engine.analyze_delay_impact("FLOOR1", 10, deps)
    assert impact["impact_count"] == 1
    assert impact["impacted_items"][0]["item_id"] == "FUR1"
    assert impact["impacted_items"][0]["delay_days"] == 10

def test_full_orchestration():
    orchestrator = WorkflowOrchestrator()
    context = {
        "items": [
            {"id": "FLOOR1", "category": "FLOORING", "is_imported": False},
            {"id": "FUR1", "category": "FURNITURE", "is_imported": True}
        ],
        "site_status": {"flooring_done": False}
    }
    result = orchestrator.orchestrate_procurement_workflow(context)
    assert result["status"] == "SUCCESS"
    assert len(result["readiness_reports"]) == 2
    assert any(r["risk_type"] == "LOGISTICS" for r in result["risks"])
    assert result["orchestration_trace"] is not None
