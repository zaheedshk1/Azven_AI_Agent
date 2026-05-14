import pytest
from src.business_ai.services.communication_service import CommunicationService
from src.business_ai.models.business_models import (
    ProjectCategory, MarketingChannel, LeadStatus, LeadPriority, LeadTemperature,
    CommunicationIntent, CommunicationTone, CommunicationChannel
)

@pytest.fixture
def comm_service():
    return CommunicationService()

@pytest.fixture
def mock_lead_data():
    return {
        "id": "LEAD_123",
        "name": "Jane Doe",
        "status": LeadStatus.QUALIFIED,
        "priority": LeadPriority.HIGH,
        "temperature": LeadTemperature.HOT,
        "category": ProjectCategory.RESIDENTIAL_VILLA,
        "source": MarketingChannel.INSTAGRAM,
        "budget": 1500000
    }

@pytest.fixture
def mock_proposal_data():
    return {
        "id": "PROP_456",
        "lead_id": "LEAD_123",
        "project_id": "PROJ_789",
        "status": "DRAFT",
        "version": "1.0",
        "sections": [],
        "quotation": {
            "id": "QUO_1",
            "proposal_id": "PROP_456",
            "boq_summaries": [],
            "total_material_cost": 500000,
            "total_labor_cost": 200000,
            "total_markup": 100000,
            "subtotal": 800000,
            "discounts": [],
            "total_final": 800000
        },
        "milestones": [],
        "contract_summary": {
            "inclusions": [], "exclusions": [], "warranties": [],
            "client_obligations": [], "validity_period": "30 days",
            "payment_terms_summary": "Standard"
        },
        "executive_summary": {"project_vision": "Luxury", "key_deliverables": [], "investment_overview": "", "timeline_summary": ""},
        "scope": {"id": "S1", "major_tasks": [], "detailed_scope": {}, "boundary_conditions": []},
        "recommendations": [],
        "pricing_narrative": {"id": "N1", "factors": [], "premium_impact_explanation": "", "transparency_statement": ""}
    }

def test_process_cycle(comm_service, mock_lead_data):
    result = comm_service.process_cycle(mock_lead_data, {"situation": "follow_up"})
    assert "email_draft" in result
    assert "orchestration" in result
    assert "engagement" in result
    assert "trace" in result
    assert result["email_draft"]["tone"] == "PROFESSIONAL"

def test_generate_email(comm_service, mock_lead_data):
    draft = comm_service.generate_email(mock_lead_data, "PROPOSAL_SHARE", "LUXURY")
    assert "Exquisite" in draft["body"]
    assert draft["tone"] == "LUXURY"

def test_draft_whatsapp(comm_service, mock_lead_data):
    msg = comm_service.draft_whatsapp(mock_lead_data, "Hello from AI Agents", "FRIENDLY")
    assert "😊" in msg["content"]
    assert msg["tone"] == "FRIENDLY"

def test_summarize_meeting(comm_service):
    summary = comm_service.summarize_meeting("MEET_1", "Transcript content...")
    assert "MEET_SUM_" in summary["id"]
    assert len(summary["action_items"]) > 0

def test_schedule_follow_up(comm_service, mock_lead_data):
    schedule = comm_service.schedule_follow_up(mock_lead_data)
    assert schedule["intent"] == "FOLLOW_UP"
    assert "SCHED_" in schedule["id"]

def test_translate_message(comm_service):
    result = comm_service.translate_message("Hello World", ["hi", "te"])
    assert "hi" in result["target_languages"]
    assert "te" in result["target_languages"]

def test_detect_escalation(comm_service):
    alert = comm_service.detect_escalation(0.2, 10)
    assert alert is not None
    assert alert["severity"] == "HIGH"
    
    no_alert = comm_service.detect_escalation(0.8, 1)
    assert no_alert is None

def test_get_communication_traces(comm_service):
    traces = comm_service.get_communication_traces("LEAD_123")
    assert len(traces) > 0
    assert "COMM_TRACE_" in traces[0]["id"]

def test_prepare_proposal_share(comm_service, mock_proposal_data):
    result = comm_service.prepare_proposal_share(mock_proposal_data, "PORTAL")
    assert result["channel"] == "PORTAL"
    assert "portal.aiagents.com" in result["share_link"]

def test_api_routes_import():
    from src.business_ai.routes.communication_routes import router
    assert router.prefix == "/business/communication"
