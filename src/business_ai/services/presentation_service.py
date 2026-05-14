from typing import List, Dict, Any, Optional
from src.business_ai.semantics.presentation_engines import StorytellingOrchestratorEngine
from src.business_ai.models.business_models import (
    PortfolioProfile, PresentationDeck, CaseStudyProfile, ProjectCategory, ClientTier
)

class PresentationService:
    """Service layer for Portfolio and Presentation intelligence."""
    def __init__(self):
        self.orchestrator = StorytellingOrchestratorEngine()

    def generate_portfolio(self, title: str, project_ids: List[str], tier: str, persona: str) -> Dict[str, Any]:
        tier_enum = ClientTier(tier)
        portfolio = self.orchestrator.create_comprehensive_portfolio(title, project_ids, tier_enum, persona)
        return portfolio.model_dump()

    def create_case_study(self, title: str) -> Dict[str, Any]:
        case_study = self.orchestrator.case_study_gen.create_case_study(title)
        return case_study.model_dump()

    def categorize_project(self, complexity: str, style: str) -> Dict[str, Any]:
        category = self.orchestrator.categorization.categorize_project(complexity, style)
        return category.model_dump()

    def generate_storytelling(self, project_name: str) -> Dict[str, Any]:
        narrative = self.orchestrator.before_after.generate_narrative(project_name)
        return narrative.model_dump()

    def build_presentation(self, title: str, persona: str) -> Dict[str, Any]:
        deck = self.orchestrator.presentation_gen.build_deck(title, persona)
        return deck.model_dump()

    def optimize_slides(self, deck_data: Dict[str, Any]) -> Dict[str, Any]:
        deck = PresentationDeck(**deck_data)
        deck.slides = self.orchestrator.deck_automation.optimize_sequence(deck)
        return deck.model_dump()

    def adapt_to_persona(self, persona: str) -> Dict[str, Any]:
        profile = self.orchestrator.persona_targeting.adapt_for_persona(persona)
        return profile.model_dump()

    def analyze_branding(self, tier: str) -> Dict[str, Any]:
        tier_enum = ClientTier(tier)
        profile = self.orchestrator.branding.get_branding_profile(tier_enum)
        return profile.model_dump()

    def get_portfolio_traces(self, portfolio_id: str) -> List[Dict[str, Any]]:
        trace = self.orchestrator.trace_engine.generate_trace(portfolio_id, "Selected high-impact transformation for luxury homeowner.")
        return [trace.model_dump()]

    def get_recommendations(self, tier: str) -> List[Dict[str, Any]]:
        tier_enum = ClientTier(tier)
        recs = self.orchestrator.recommendation.get_recommendations(tier_enum)
        return [{"id": f"REC_{i}", "project_id": rid} for i, rid in enumerate(recs)]

    def export_preview(self, portfolio_id: str) -> Dict[str, Any]:
        return {
            "portfolio_id": portfolio_id,
            "export_ready": True,
            "formats_available": self.orchestrator.multi_format.prepare_formats(),
            "preview_url": f"/previews/portfolio_{portfolio_id}.pdf"
        }
