from typing import List, Dict, Any, Optional
from src.business_ai.semantics.business_semantic_engines import BusinessSemanticOrchestrator
from src.business_ai.models.business_models import (
    LeadStatus, LeadPriority, ClientTier, ProjectCategory,
    MarketingChannel, CampaignType, CRMStage, BusinessSemanticTrace
)

class BusinessSemanticService:
    """Service layer for business and marketing semantics."""
    def __init__(self):
        self.orchestrator = BusinessSemanticOrchestrator()

    def analyze_business_context(self, data: Dict[str, Any]) -> Dict[str, Any]:
        return self.orchestrator.analyze_business_context(data)

    def classify_lead(self, data: Dict[str, Any]) -> Dict[str, Any]:
        lead = self.orchestrator.lead_classifier.classify_lead(data)
        return lead.model_dump()

    def analyze_persona(self, lead_data: Dict[str, Any]) -> Dict[str, Any]:
        lead = self.orchestrator.lead_classifier.classify_lead(lead_data)
        persona = self.orchestrator.persona_engine.analyze_persona(lead)
        return persona.model_dump()

    def analyze_crm_stage(self, stage: CRMStage) -> Dict[str, Any]:
        return self.orchestrator.crm.analyze_stage(stage)

    def classify_campaign(self, data: Dict[str, Any]) -> Dict[str, Any]:
        campaign = self.orchestrator.campaign_engine.classify_campaign(data)
        return campaign.model_dump()

    def analyze_proposal(self, category: ProjectCategory, tier: ClientTier) -> Dict[str, Any]:
        proposal = self.orchestrator.proposal_engine.analyze_proposal(category, tier)
        return proposal.model_dump()

    def analyze_brand(self, tier: ClientTier) -> Dict[str, Any]:
        brand = self.orchestrator.brand_engine.analyze_positioning(tier)
        return brand.model_dump()

    def get_ontology(self) -> Dict[str, Any]:
        return self.orchestrator.ontology.get_ontology()

    def get_traces(self, lead_id: str) -> List[Dict[str, Any]]:
        # Mocking trace retrieval
        trace = self.orchestrator.trace_engine.generate_trace(
            action="FETCH_TRACES",
            subject_id=lead_id,
            logic=["Retrieving historical business traces for subject."],
            semantics=["HISTORY", "AUDIT"]
        )
        return [trace.model_dump()]
