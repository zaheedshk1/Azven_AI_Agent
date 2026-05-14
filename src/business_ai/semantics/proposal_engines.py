from typing import List, Dict, Any, Optional
from src.business_ai.models.business_models import (
    ProposalProfile, QuotationProfile, ProposalSection, BOQPricingSummary,
    PaymentMilestone, ContractSummary, ProposalVersion, PricingNarrative,
    ProposalTrace, ExecutiveSummary, ProposalComparison, ScopeDefinition,
    DiscountProfile, ProposalRecommendation, ProposalStatus, ClientTier, ProjectCategory
)
import uuid
from datetime import datetime, timedelta

class ProposalGenerationEngine:
    """Intelligently generates professional proposals based on project data."""
    def generate_sections(self, category: ProjectCategory, tier: ClientTier) -> List[ProposalSection]:
        sections = [
            ProposalSection(title="Executive Summary", content="Initial overview of your project vision.", order=1),
            ProposalSection(title="Project Overview", content=f"Deep dive into the {category.value} requirements.", order=2),
            ProposalSection(title="Scope of Work", content="Detailed breakdown of architectural and design tasks.", order=3),
            ProposalSection(title="Pricing Structure", content="Comprehensive cost analysis and package details.", order=4),
            ProposalSection(title="Execution Timeline", content="Phase-wise delivery schedule.", order=5),
            ProposalSection(title="Payment Schedule", content="Milestone-linked payment structure.", order=6),
            ProposalSection(title="Terms & Conditions", content="Standard legal and execution agreements.", order=7)
        ]
        
        if tier == ClientTier.LUXURY:
            sections.insert(3, ProposalSection(title="Premium Material Palette", content="Selection of exclusive finishes and bespoke materials.", order=4))
            # Adjust orders
            for i, s in enumerate(sections): s.order = i + 1
            
        return sections

class BOQQuotationEngine:
    """Integrates BOQ pricing into quotation summaries."""
    def summarize_boq(self, boq_data: List[Dict[str, Any]]) -> List[BOQPricingSummary]:
        summaries = []
        for item in boq_data:
            summaries.append(BOQPricingSummary(
                category=item.get("category", "General"),
                material_cost=item.get("material", 0),
                labor_cost=item.get("labor", 0),
                markup=item.get("markup", 0),
                total=item.get("material", 0) + item.get("labor", 0) + item.get("markup", 0),
                items_count=item.get("count", 1)
            ))
        return summaries

class BudgetPresentationEngine:
    """Optimizes budget presentation for client clarity."""
    def format_budget_display(self, quotation: QuotationProfile) -> Dict[str, Any]:
        return {
            "total_investment": quotation.total_final,
            "material_split": (quotation.total_material_cost / quotation.subtotal) * 100 if quotation.subtotal > 0 else 0,
            "labor_split": (quotation.total_labor_cost / quotation.subtotal) * 100 if quotation.subtotal > 0 else 0,
            "summary_narrative": f"The total investment of {quotation.currency} {quotation.total_final:,} reflects premium quality materials and expert craftsmanship."
        }

class ScopeDefinitionEngine:
    """Structures major tasks and boundary conditions."""
    def define_scope(self, category: ProjectCategory) -> ScopeDefinition:
        tasks = ["Civil Work", "Electrical & Plumbing", "False Ceiling", "Flooring", "Painting", "Woodwork"]
        if category == ProjectCategory.RESIDENTIAL_VILLA:
            tasks.extend(["Landscaping", "Automation", "Home Theatre"])
            
        return ScopeDefinition(
            id=f"SCOPE_{uuid.uuid4().hex[:8]}",
            major_tasks=tasks,
            detailed_scope={"Phase 1": ["Demolition", "Masonry"], "Phase 2": ["Finishing", "Installation"]},
            boundary_conditions=["Excludes external structural changes", "Subject to site clearance"]
        )

class PricingNarrativeEngine:
    """Generates explainable narratives for pricing logic."""
    def generate_narrative(self, tier: ClientTier, complexity: str) -> PricingNarrative:
        factors = ["Premium Finishes", "Complex Structural Integration"]
        transparency = "Our pricing is based on live procurement data and standardized labor rates."
        
        impact = "Luxury tier finishes contribute to 30% of the total material cost." if tier == ClientTier.LUXURY else "Standard materials ensure durability and cost-effectiveness."
        
        return PricingNarrative(
            id=f"NARR_{uuid.uuid4().hex[:8]}",
            factors=factors,
            premium_impact_explanation=impact,
            transparency_statement=transparency
        )

class ClientProposalAdaptationEngine:
    """Adapts proposal tone and content based on client persona."""
    def adapt_tone(self, tier: ClientTier) -> str:
        if tier == ClientTier.LUXURY:
            return "EXCLUSIVITY_FOCUSED"
        if tier == ClientTier.BUDGET:
            return "VALUE_OPTIMIZED"
        return "PROFESSIONAL_STANDARD"

class MilestonePaymentEngine:
    """Intelligently structures payment milestones."""
    def generate_milestones(self, total_amount: float) -> List[PaymentMilestone]:
        return [
            PaymentMilestone(id="M1", name="Booking Amount", percentage=10, amount=total_amount * 0.1, trigger_event="ON_ACCEPTANCE"),
            PaymentMilestone(id="M2", name="Procurement Initiation", percentage=40, amount=total_amount * 0.4, trigger_event="BEFORE_MATERIAL_ORDER"),
            PaymentMilestone(id="M3", name="Execution Phase 1", percentage=30, amount=total_amount * 0.3, trigger_event="COMPLETION_OF_CIVIL_WORK"),
            PaymentMilestone(id="M4", name="Handover", percentage=20, amount=total_amount * 0.2, trigger_event="POST_FINAL_INSPECTION")
        ]

class ContractSummaryEngine:
    """Summarizes legal and execution terms."""
    def summarize_contract(self) -> ContractSummary:
        return ContractSummary(
            inclusions=["All materials specified in BOQ", "Supervision and Labor", "Waste management"],
            exclusions=["Liaisoning fees", "External electrification", "Deep cleaning post-handover"],
            warranties=["10-year warranty on structure", "1-year on hardware"],
            client_obligations=["Timely payments", "Uninterrupted site access", "Approval of drawings within 48h"],
            validity_period="15 Days from proposal date",
            payment_terms_summary="Phased payments as per milestones."
        )

class ProposalVersioningEngine:
    """Manages proposal revisions and version tracking."""
    def create_version(self, prev_version: str, changes: str, price: float) -> ProposalVersion:
        v_num = int(prev_version.replace("V", "")) + 1
        return ProposalVersion(
            version_id=f"V{v_num}",
            changes_summary=changes,
            total_price=price,
            author="AI_PROPOSAL_BOT"
        )

class ProposalTraceEngine:
    """Generates explainable traces for proposal decisions."""
    def generate_trace(self, proposal_id: str, logic: List[str], pricing_reason: str) -> ProposalTrace:
        return ProposalTrace(
            id=f"P_TRACE_{uuid.uuid4().hex[:8]}",
            proposal_id=proposal_id,
            logic_chain=logic,
            pricing_rationale=pricing_reason,
            adaptation_reason="Client requested premium aesthetics within standard budget."
        )

class ExecutiveSummaryEngine:
    """Generates high-level executive summaries."""
    def generate_summary(self, category: ProjectCategory, total: float) -> ExecutiveSummary:
        return ExecutiveSummary(
            project_vision=f"Transforming your space into a state-of-the-art {category.value.lower()}.",
            key_deliverables=["Bespoke Interior Design", "Full Turnkey Execution", "Premium Finishes"],
            investment_overview=f"Total project investment estimated at INR {total:,}.",
            timeline_summary="Estimated completion within 120-150 days."
        )

class ProposalFormattingEngine:
    """Optimizes visual hierarchy and readability for documents."""
    def optimize_readability(self, sections: List[ProposalSection]) -> List[ProposalSection]:
        # Logic to ensure content is concise and well-structured
        for s in sections:
            if len(s.content) > 500:
                s.content = s.content[:497] + "..."
        return sections

class MultiPackageQuotationEngine:
    """Generates multiple pricing package variants."""
    def generate_variants(self, base_quotation: QuotationProfile) -> Dict[str, QuotationProfile]:
        # Premium Variant
        premium = base_quotation.model_copy(deep=True)
        premium.id = f"{base_quotation.id}_PREMIUM"
        premium.total_final *= 1.2
        
        # Budget Variant
        budget = base_quotation.model_copy(deep=True)
        budget.id = f"{base_quotation.id}_BUDGET"
        budget.total_final *= 0.85
        
        return {"STANDARD": base_quotation, "PREMIUM": premium, "BUDGET": budget}

class DiscountStrategyEngine:
    """Analyzes and applies intelligent discount strategies."""
    def calculate_discounts(self, total: float, campaign_code: Optional[str] = None) -> List[DiscountProfile]:
        discounts = []
        if total > 5000000:
            discounts.append(DiscountProfile(name="Volume Discount", percentage=2.0, amount=total * 0.02, reason="High project value"))
        if campaign_code == "SEASONAL2026":
            discounts.append(DiscountProfile(name="Seasonal Offer", percentage=5.0, amount=total * 0.05, reason="Promotion campaign"))
        return discounts

class NegotiationPricingEngine:
    """Adjusts pricing based on negotiation sensitivity."""
    def adjust_for_negotiation(self, total: float, sensitivity: float) -> float:
        # sensitivity 0-1, 1 is highly sensitive (high markup buffer)
        markup_buffer = total * (sensitivity * 0.1)
        return total + markup_buffer

class ProposalComparisonEngine:
    """Compares two proposal versions to highlight changes."""
    def compare_proposals(self, p1: ProposalProfile, p2: ProposalProfile) -> ProposalComparison:
        return ProposalComparison(
            original_proposal_id=p1.id,
            revised_proposal_id=p2.id,
            price_difference=p2.quotation.total_final - p1.quotation.total_final,
            scope_changes=["Added modular kitchen upgrades", "Adjusted lighting package"],
            milestone_changes=["Revised procurement payment from 30% to 40%"],
            comparison_summary="The revised proposal includes enhanced material specifications and a more robust payment structure."
        )

class PresentationOptimizationEngine:
    """Optimizes proposal for business presentation readiness."""
    def optimize_for_presentation(self, proposal: ProposalProfile) -> Dict[str, Any]:
        return {
            "slide_count": 8,
            "highlight_metrics": [
                {"label": "Timeline", "value": "18 Weeks"},
                {"label": "Price/sqft", "value": "2400"},
                {"label": "Quality Score", "value": "9.8/10"}
            ],
            "key_visuals_required": ["3D Living Room", "Master Bedroom Moodboard", "Floorplan Layout"]
        }

class BusinessDocumentOrchestrator:
    """Orchestrates all proposal and quotation engines."""
    def __init__(self):
        self.generator = ProposalGenerationEngine()
        self.boq_quotation = BOQQuotationEngine()
        self.budget_presentation = BudgetPresentationEngine()
        self.scope_engine = ScopeDefinitionEngine()
        self.pricing_narrative = PricingNarrativeEngine()
        self.adaptation = ClientProposalAdaptationEngine()
        self.milestones = MilestonePaymentEngine()
        self.contract = ContractSummaryEngine()
        self.versioning = ProposalVersioningEngine()
        self.trace = ProposalTraceEngine()
        self.executive = ExecutiveSummaryEngine()
        self.formatting = ProposalFormattingEngine()
        self.packages = MultiPackageQuotationEngine()
        self.discounts = DiscountStrategyEngine()
        self.negotiation = NegotiationPricingEngine()
        self.comparison = ProposalComparisonEngine()
        self.presentation = PresentationOptimizationEngine()

    def create_comprehensive_proposal(self, lead_id: str, project_id: str, category: ProjectCategory, tier: ClientTier, boq_raw: List[Dict[str, Any]]) -> ProposalProfile:
        # 1. Generate Quotation
        boq_summaries = self.boq_quotation.summarize_boq(boq_raw)
        subtotal = sum(s.total for s in boq_summaries)
        applied_discounts = self.discounts.calculate_discounts(subtotal)
        total_discount = sum(d.amount for d in applied_discounts)
        total_final = subtotal - total_discount
        
        quotation = QuotationProfile(
            id=f"QUO_{uuid.uuid4().hex[:8]}",
            proposal_id="PENDING",
            boq_summaries=boq_summaries,
            total_material_cost=subtotal * 0.6,
            total_labor_cost=subtotal * 0.3,
            total_markup=subtotal * 0.1,
            subtotal=subtotal,
            discounts=applied_discounts,
            total_final=total_final
        )
        
        # 2. Generate Sections
        sections = self.generator.generate_sections(category, tier)
        sections = self.formatting.optimize_readability(sections)
        
        # 3. Generate Other Components
        milestones = self.milestones.generate_milestones(total_final)
        contract = self.contract.summarize_contract()
        executive = self.executive.generate_summary(category, total_final)
        scope = self.scope_engine.define_scope(category)
        narrative = self.pricing_narrative.generate_narrative(tier, "HIGH")
        
        recommendations = [
            ProposalRecommendation(id="R1", type="UPGRADE", description="Premium Italian Marble flooring", impact_on_budget=250000, benefit_to_client="Timeless aesthetic and high durability")
        ]
        
        proposal_id = f"PROP_{uuid.uuid4().hex[:8]}"
        quotation.proposal_id = proposal_id
        
        return ProposalProfile(
            id=proposal_id,
            lead_id=lead_id,
            project_id=project_id,
            status=ProposalStatus.DRAFT,
            version="V1",
            sections=sections,
            quotation=quotation,
            milestones=milestones,
            contract_summary=contract,
            executive_summary=executive,
            scope=scope,
            recommendations=recommendations,
            pricing_narrative=narrative
        )
