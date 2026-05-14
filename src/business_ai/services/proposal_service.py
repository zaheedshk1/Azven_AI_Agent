from typing import List, Dict, Any, Optional
from src.business_ai.semantics.proposal_engines import BusinessDocumentOrchestrator
from src.business_ai.models.business_models import (
    ProposalProfile, QuotationProfile, ProjectCategory, ClientTier, ProposalStatus
)

class ProposalService:
    """Service layer for Proposal and Quotation intelligence."""
    def __init__(self):
        self.orchestrator = BusinessDocumentOrchestrator()

    def generate_proposal(self, lead_id: str, project_id: str, category: str, tier: str, boq_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        cat_enum = ProjectCategory(category)
        tier_enum = ClientTier(tier)
        proposal = self.orchestrator.create_comprehensive_proposal(lead_id, project_id, cat_enum, tier_enum, boq_data)
        return proposal.model_dump()

    def analyze_boq_quotation(self, boq_raw: List[Dict[str, Any]]) -> Dict[str, Any]:
        summaries = self.orchestrator.boq_quotation.summarize_boq(boq_raw)
        subtotal = sum(s.total for s in summaries)
        return {
            "summaries": [s.model_dump() for s in summaries],
            "subtotal": subtotal,
            "currency": "INR"
        }

    def generate_pricing_narrative(self, tier: str, complexity: str) -> Dict[str, Any]:
        tier_enum = ClientTier(tier)
        narrative = self.orchestrator.pricing_narrative.generate_narrative(tier_enum, complexity)
        return narrative.model_dump()

    def generate_milestones(self, total_amount: float) -> List[Dict[str, Any]]:
        milestones = self.orchestrator.milestones.generate_milestones(total_amount)
        return [m.model_dump() for m in milestones]

    def summarize_contract_terms(self) -> Dict[str, Any]:
        summary = self.orchestrator.contract.summarize_contract()
        return summary.model_dump()

    def compare_proposal_versions(self, p1_data: Dict[str, Any], p2_data: Dict[str, Any]) -> Dict[str, Any]:
        p1 = ProposalProfile(**p1_data)
        p2 = ProposalProfile(**p2_data)
        comparison = self.orchestrator.comparison.compare_proposals(p1, p2)
        return comparison.model_dump()

    def adapt_proposal_to_client(self, proposal_id: str, tier: str) -> Dict[str, Any]:
        tier_enum = ClientTier(tier)
        tone = self.orchestrator.adaptation.adapt_tone(tier_enum)
        return {
            "proposal_id": proposal_id,
            "adapted_tone": tone,
            "client_tier": tier
        }

    def get_proposal_traces(self, proposal_id: str) -> List[Dict[str, Any]]:
        trace = self.orchestrator.trace.generate_trace(
            proposal_id, 
            ["Analyzing BOQ categories", "Applying tier-specific formatting", "Generating milestone schedule"],
            "Pricing derived from standard market rates with 10% builder markup."
        )
        return [trace.model_dump()]

    def get_recommendations(self, proposal_id: str) -> List[Dict[str, Any]]:
        return [
            {
                "id": "REC_01",
                "type": "UPGRADE",
                "description": "Switch to premium zero-VOC paint",
                "impact": 50000
            }
        ]

    def export_preview(self, proposal_id: str) -> Dict[str, Any]:
        return {
            "proposal_id": proposal_id,
            "export_ready": True,
            "formats_available": ["PDF", "PPTX", "DOCX"],
            "preview_url": f"/previews/{proposal_id}.pdf"
        }
