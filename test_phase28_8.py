import pytest
import asyncio
from src.business_ai.services.realtime_business_service import RealTimeBusinessService
from src.business_ai.models.business_models import BusinessEventType

@pytest.fixture
def rt_service():
    return RealTimeBusinessService()

@pytest.fixture
def anyio_backend():
    return 'asyncio'

@pytest.mark.anyio
async def test_process_crm_event(rt_service):
    payload = {"lead_id": "LEAD_RT_1", "sub_type": "PROPOSAL_ACCEPTED", "desc": "Client accepted the luxury villa proposal."}
    result = await rt_service.process_event("CRM_EVENT", payload)
    
    assert "crm_profile" in result
    assert result["crm_profile"]["impact_score"] == 0.9
    assert "trace" in result
    assert "event_stream" in result

@pytest.mark.anyio
async def test_process_kpi_update(rt_service):
    payload = {"name": "active_pipeline", "old": 1000000, "new": 1200000}
    result = await rt_service.process_event("KPI_UPDATE", payload)
    
    assert "kpi_profile" in result
    assert result["kpi_profile"]["change_percentage"] == 20.0
    assert "trace" in result

@pytest.mark.anyio
async def test_anomaly_detection_integration(rt_service):
    # Trigger an anomaly through event processing
    payload = {"value": 5, "threshold": 50}
    result = await rt_service.process_event("REVENUE_EVENT", payload)
    
    assert "anomaly" in result
    assert result["anomaly"]["anomaly_type"] == "SUDDEN_DROP"
    assert "executive_alert" in result
    assert result["executive_alert"]["severity"] == "HIGH"

def test_monitor_conversions(rt_service):
    result = rt_service.monitor_conversions(15, 100)
    assert result["conversion_rate"] == 0.15
    assert result["trend"] == "RISING"

def test_monitor_revenue(rt_service):
    result = rt_service.monitor_revenue(120000, 100000)
    assert result["variance"] == 20000
    assert "LEAD_001" in result["top_contributing_leads"]

def test_propagate_health(rt_service):
    scores = {"CRM": 90, "Marketing": 85, "Financial": 88}
    result = rt_service.propagate_health(scores)
    assert result["health_score"] == 87.66666666666667
    assert result["overall_status"] == "HIGH_GROWTH"

def test_generate_executive_alert(rt_service):
    alert = rt_service.generate_executive_alert("Major Revenue Risk", "CRITICAL", "Immediate Budget Reallocation")
    assert "EXEC_AL_" in alert["id"]
    assert alert["severity"] == "CRITICAL"

def test_get_live_dashboard(rt_service):
    dashboard = rt_service.get_live_dashboard()
    assert dashboard["active_leads"] == 150
    assert dashboard["global_health_score"] == 85.0

def test_api_routes_import():
    from src.business_ai.routes.realtime_business_routes import router
    assert router.prefix == "/business/realtime"

@pytest.mark.anyio
async def test_websocket_manager_broadcast():
    from src.business_ai.services.business_ws_manager import business_ws_manager
    # Mock broadcast check - should not fail even with 0 connections
    await business_ws_manager.broadcast({"test": "data"})
    assert True
