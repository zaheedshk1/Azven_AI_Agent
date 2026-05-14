from typing import List, Dict, Any, Optional
from src.business_ai.semantics.crm_engines import CRMOrchestratorEngine
from src.business_ai.models.business_models import (
    LeadProfile, CRMStage, LeadPriorityProfile, CRMTrace
)

class CRMService:
    """Service layer for CRM and lead intelligence."""
    def __init__(self):
        self.orchestrator = CRMOrchestratorEngine()

    def analyze_lead(self, lead_data: Dict[str, Any]) -> Dict[str, Any]:
        return self.orchestrator.analyze_lead_opportunity(lead_data)

    def score_lead(self, lead_id: str, budget: float, activity: float) -> Dict[str, Any]:
        # Helper to create lead object for engine
        from src.business_ai.models.business_models import ProjectCategory, MarketingChannel, LeadStatus, LeadPriority, LeadTemperature
        lead = LeadProfile(
            id=lead_id,
            name="Manual Score",
            status=LeadStatus.NEW,
            priority=LeadPriority.MEDIUM,
            temperature=LeadTemperature.WARM,
            category=ProjectCategory.RESIDENTIAL_APARTMENT,
            source=MarketingChannel.WEBSITE,
            estimated_budget=budget
        )
        profile = self.orchestrator.scoring.score_lead(lead, activity)
        return profile.model_dump()

    def qualify_client(self, lead_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        profile = self.orchestrator.qualification.qualify_client(lead_id, data)
        return profile.model_dump()

    def generate_followup(self, lead_id: str, days_inactive: int) -> Dict[str, Any]:
        # Mocking lead fetch
        from src.business_ai.models.business_models import ProjectCategory, MarketingChannel, LeadStatus, LeadPriority, LeadTemperature
        lead = LeadProfile(
            id=lead_id,
            name="Followup Client",
            status=LeadStatus.CONTACTED,
            priority=LeadPriority.HIGH,
            temperature=LeadTemperature.HOT,
            category=ProjectCategory.RESIDENTIAL_VILLA,
            source=MarketingChannel.REFERRAL,
            estimated_budget=800000
        )
        recommendation = self.orchestrator.automation.generate_recommendation(lead, days_inactive)
        return recommendation.model_dump()

    def summarize_conversation(self, lead_id: str, transcript: str) -> Dict[str, Any]:
        summary = self.orchestrator.summary.summarize_conversation(lead_id, transcript)
        return summary.model_dump()

    def predict_sales(self, lead_id: str, stage: CRMStage) -> Dict[str, Any]:
        date = self.orchestrator.prediction.predict_conversion_date(lead_id, stage)
        return {"lead_id": lead_id, "estimated_conversion_date": date}

    def forecast_opportunity(self, leads_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        from src.business_ai.models.business_models import LeadProfile
        leads = [LeadProfile(**l) for l in leads_data]
        forecast = self.orchestrator.forecast.forecast_revenue(leads)
        return forecast.model_dump()

    def analyze_pipeline(self) -> Dict[str, Any]:
        return {
            "funnel": {"inquiry": 100, "qualification": 60, "proposal": 30, "negotiation": 15, "closed": 10},
            "bottlenecks": ["Slow proposal-to-negotiation transition in Luxury tier"],
            "pipeline_value": 4500000
        }

    def get_traces(self, lead_id: str) -> List[Dict[str, Any]]:
        trace = self.orchestrator.trace.generate_trace(
            "FETCH_CRM_TRACES", lead_id, ["Retrieving historical CRM traces for lead."]
        )
        return [trace.model_dump()]

    def get_recommendations(self, lead_id: str) -> List[str]:
        return [
            "Schedule site visit ASAP",
            "Offer 5% seasonal discount to close by month-end"
        ]

    def get_reminders(self, lead_id: str) -> List[str]:
        return self.orchestrator.reminder.get_overdue_tasks(lead_id)

    def rank_priority(self, leads_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        # Ranks multiple leads by priority
        results = []
        for l in leads_data:
            analysis = self.analyze_lead(l)
            results.append({
                "lead_id": analysis["lead"]["id"],
                "score": analysis["priority_profile"]["score"],
                "rank": analysis["opportunity_score"]["overall_opportunity_rank"]
            })
        return sorted(results, key=lambda x: x["score"], reverse=True)
