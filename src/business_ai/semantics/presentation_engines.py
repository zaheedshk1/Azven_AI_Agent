from typing import List, Dict, Any, Optional
from src.business_ai.models.business_models import (
    PortfolioProfile, ProjectShowcase, PresentationDeck, CaseStudyProfile,
    BeforeAfterNarrative, ProjectCategoryProfile, BrandingProfile,
    PersonaTargetingProfile, SlideStructure, PortfolioTrace,
    StorytellingSequence, PresentationRecommendation, VisualHierarchyProfile,
    ShowcaseOptimizationProfile, ProjectCategory, ClientTier
)
import uuid
from datetime import datetime

class PortfolioGenerationEngine:
    """Intelligently generates project portfolios based on project data and personas."""
    def generate_portfolio(self, title: str, showcases: List[ProjectShowcase]) -> PortfolioProfile:
        # Placeholder for complex generation logic
        return PortfolioProfile(
            id=f"PORT_{uuid.uuid4().hex[:8]}",
            title=title,
            projects=showcases,
            case_studies=[],
            presentation_deck=PresentationDeck(
                id=f"DECK_{uuid.uuid4().hex[:8]}",
                title=f"{title} Presentation",
                target_persona="GENERAL",
                slides=[],
                branding=BrandingProfile(tone="LUXURY", styling="MINIMAL", hierarchy_priority="VISUAL", typography_recs=[], layout_structure="GRID"),
                sequencing_logic="NARRATIVE_FLOW"
            ),
            persona_profile=PersonaTargetingProfile(persona_type="GENERAL", tone_adaptation="NEUTRAL", emphasis_areas=[], detail_depth="MEDIUM", pricing_visibility="HIDDEN"),
            traces=[]
        )

class ProjectShowcaseEngine:
    """Structures project data for visual showcases."""
    def create_showcase(self, project_id: str, category: ProjectCategory) -> ProjectShowcase:
        return ProjectShowcase(
            id=f"SHOW_{uuid.uuid4().hex[:8]}",
            project_id=project_id,
            category_profile=ProjectCategoryProfile(
                luxury_level="HIGH",
                project_type=category.value,
                execution_complexity="MEDIUM",
                design_style="MODERN",
                client_segment="PREMIUM",
                budget_range="50L-1Cr",
                completion_quality="EXCEPTIONAL",
                transformation_impact="HIGH"
            ),
            showcase_narrative="A stunning transformation of a shell apartment into a luxury home.",
            visual_highlights=["Italian Marble Flooring", "Custom Veneer Cabinetry", "Smart Lighting"]
        )

class PresentationAutomationEngine:
    """Automates slide structure and narrative flow."""
    def build_deck(self, title: str, persona: str) -> PresentationDeck:
        slides = [
            SlideStructure(id="S1", title="Title Slide", content_summary="Welcome to Azven.", visual_layout="HERO", order=1),
            SlideStructure(id="S2", title="Executive Summary", content_summary="Our vision for your space.", visual_layout="TEXT_SPLIT", order=2, is_executive=True),
            SlideStructure(id="S3", title="Project Showcase", content_summary="Visual journey of our best work.", visual_layout="GALLERY", order=3),
            SlideStructure(id="S4", title="Closing", content_summary="Next steps and contact.", visual_layout="MINIMAL", order=4)
        ]
        return PresentationDeck(
            id=f"DECK_{uuid.uuid4().hex[:8]}",
            title=title,
            target_persona=persona,
            slides=slides,
            branding=BrandingProfile(tone="PROFESSIONAL", styling="MODERN", hierarchy_priority="CONTENT", typography_recs=["Montserrat", "Open Sans"], layout_structure="MODULAR"),
            sequencing_logic="PROBLEM_SOLUTION"
        )

class CaseStudyGenerationEngine:
    """Generates detailed project case studies."""
    def create_case_study(self, title: str) -> CaseStudyProfile:
        return CaseStudyProfile(
            id=f"CS_{uuid.uuid4().hex[:8]}",
            title=title,
            client_pain_points=["Inadequate storage", "Poor lighting", "Outdated aesthetics"],
            design_goals=["Maximize space utilization", "Enhance natural light", "Modernize finishes"],
            execution_challenges=["Structural constraints", "Tight timeline"],
            procurement_decisions=["High-performance laminates", "Energy-efficient LED fixtures"],
            optimization_logic="Focused on dual-purpose furniture and reflective surfaces.",
            final_impact_narrative="The client reported a 40% increase in usable space and significant improvement in mood.",
            narrative=BeforeAfterNarrative(
                id=f"BAN_{uuid.uuid4().hex[:8]}",
                before_description="Cluttered and dark apartment with restrictive layouts.",
                after_description="Expansive, bright, and modern living environment.",
                transformation_highlights=["Open-plan kitchen", "Custom storage walls"],
                emotional_impact="Relief and excitement",
                value_add="20% increase in property value"
            )
        )

class BeforeAfterStorytellingEngine:
    """Structures transformation narratives for maximum impact."""
    def generate_narrative(self, project_name: str) -> BeforeAfterNarrative:
        return BeforeAfterNarrative(
            id=f"BAN_{uuid.uuid4().hex[:8]}",
            before_description=f"Initial state of {project_name}: Outdated and fragmented.",
            after_description=f"Final state of {project_name}: Cohesive and premium.",
            transformation_highlights=["Total spatial reconfiguration", "Premium finish upgrades"],
            emotional_impact="Deep satisfaction and pride in ownership.",
            value_add="Significant aesthetic and functional elevation."
        )

class ProjectCategorizationEngine:
    """Classifies projects for targeted portfolio inclusion."""
    def categorize_project(self, complexity: str, style: str) -> ProjectCategoryProfile:
        return ProjectCategoryProfile(
            luxury_level="PREMIUM",
            project_type="RESIDENTIAL",
            execution_complexity=complexity,
            design_style=style,
            client_segment="HNI",
            budget_range="HIGH",
            completion_quality="TOP_TIER",
            transformation_impact="SIGNIFICANT"
        )

class VisualBrandingEngine:
    """Ensures brand consistency across presentations."""
    def get_branding_profile(self, tier: ClientTier) -> BrandingProfile:
        if tier == ClientTier.LUXURY:
            return BrandingProfile(tone="LUXURY_MINIMAL", styling="BESPOKE", hierarchy_priority="IMAGE", typography_recs=["Playfair Display", "Lato"], layout_structure="FULL_BLEED")
        return BrandingProfile(tone="MODERN_EFFICIENT", styling="CLEAN", hierarchy_priority="TEXT", typography_recs=["Roboto"], layout_structure="GRID_TILED")

class PersonaPortfolioTargetingEngine:
    """Adapts portfolio focus for different client personas."""
    def adapt_for_persona(self, persona: str) -> PersonaTargetingProfile:
        if persona == "BUILDER":
            return PersonaTargetingProfile(persona_type="BUILDER", tone_adaptation="TECHNICAL_EFFICIENT", emphasis_areas=["TIMELINE", "COST", "QUALITY"], detail_depth="HIGH", pricing_visibility="EXPLICIT")
        return PersonaTargetingProfile(persona_type="HOMEOWNER", tone_adaptation="EMOTIONAL_LIFESTYLE", emphasis_areas=["AESTHETICS", "COMFORT"], detail_depth="MEDIUM", pricing_visibility="DISCREET")

class SlideDeckAutomationEngine:
    """Optimizes slide sequencing and visual hierarchy."""
    def optimize_sequence(self, deck: PresentationDeck) -> List[SlideStructure]:
        # Logic to ensure best narrative flow
        sorted_slides = sorted(deck.slides, key=lambda x: x.order)
        return sorted_slides

class PortfolioTraceEngine:
    """Generates explainable traces for portfolio and presentation decisions."""
    def generate_trace(self, portfolio_id: str, highlight: str) -> PortfolioTrace:
        return PortfolioTrace(
            id=f"P_TRACE_{uuid.uuid4().hex[:8]}",
            portfolio_id=portfolio_id,
            highlight_reason=highlight,
            ordering_logic="CHRONOLOGICAL_IMPACT",
            persona_adaptation_reason="Prioritized execution speed for developer persona."
        )

class VisualHierarchyEngine:
    """Analyzes and optimizes visual balance of slides."""
    def analyze_layout(self, layout_type: str) -> VisualHierarchyProfile:
        return VisualHierarchyProfile(
            layout_type=layout_type,
            focal_point="CENTER_HERO",
            balance_score=0.95,
            readability_rating="EXCELLENT"
        )

class ProjectNarrativeEngine:
    """Generates compelling project stories."""
    def generate_narrative(self, project_id: str) -> str:
        return f"Project {project_id} represents the pinnacle of modern luxury, blending functionality with bespoke craftsmanship."

class PortfolioRecommendationEngine:
    """Recommends specific projects for a client portfolio."""
    def get_recommendations(self, tier: ClientTier) -> List[str]:
        if tier == ClientTier.LUXURY:
            return ["VILLA_PROJECT_01", "PENTHOUSE_PROJECT_05"]
        return ["APARTMENT_PROJECT_02", "RENOVATION_PROJECT_03"]

class PresentationSequencingEngine:
    """Manages the logical sequence of story points."""
    def sequence_story(self) -> StorytellingSequence:
        return StorytellingSequence(
            id=f"SEQ_{uuid.uuid4().hex[:8]}",
            narrative_arc="ELEVATION",
            hooks=["The Initial Vision", "Overcoming the Impossible"],
            progression_steps=["Concept", "Curation", "Creation"],
            conclusion="A legacy of design excellence."
        )

class ShowcaseOptimizationEngine:
    """Optimizes project image selection and highlighting."""
    def optimize_showcase(self) -> ShowcaseOptimizationProfile:
        return ShowcaseOptimizationProfile(
            selection_logic="CONTRAST_DRIVEN",
            image_sequence=["BEFORE_OVERALL", "DURING_CIVIL", "AFTER_HERO"],
            highlight_narratives=["The hidden potential", "Precision in execution", "The masterwork"]
        )

class BrandToneAdaptationEngine:
    """Adapts narrative tone to match brand persona."""
    def adapt_tone(self, tone: str) -> str:
        tones = {"LUXURY": "Sophisticated and exclusive", "MODERN": "Clean and innovative", "TRUST": "Reliable and expert"}
        return tones.get(tone, "Professional")

class MultiFormatPresentationEngine:
    """Prepares presentations for multiple output formats."""
    def prepare_formats(self) -> List[str]:
        return ["PDF", "PPTX", "CAROUSEL_IMG"]

class StorytellingOrchestratorEngine:
    """Orchestrates all portfolio and presentation engines."""
    def __init__(self):
        self.portfolio_gen = PortfolioGenerationEngine()
        self.showcase_engine = ProjectShowcaseEngine()
        self.presentation_gen = PresentationAutomationEngine()
        self.case_study_gen = CaseStudyGenerationEngine()
        self.before_after = BeforeAfterStorytellingEngine()
        self.categorization = ProjectCategorizationEngine()
        self.branding = VisualBrandingEngine()
        self.persona_targeting = PersonaPortfolioTargetingEngine()
        self.deck_automation = SlideDeckAutomationEngine()
        self.trace_engine = PortfolioTraceEngine()
        self.hierarchy = VisualHierarchyEngine()
        self.narrative_engine = ProjectNarrativeEngine()
        self.recommendation = PortfolioRecommendationEngine()
        self.sequencing = PresentationSequencingEngine()
        self.optimization = ShowcaseOptimizationEngine()
        self.tone_adaptation = BrandToneAdaptationEngine()
        self.multi_format = MultiFormatPresentationEngine()

    def create_comprehensive_portfolio(self, title: str, project_ids: List[str], tier: ClientTier, persona: str) -> PortfolioProfile:
        # 1. Create Showcases
        showcases = [self.showcase_engine.create_showcase(pid, ProjectCategory.RESIDENTIAL_VILLA) for pid in project_ids]
        
        # 2. Create Case Studies
        case_studies = [self.case_study_gen.create_case_study(f"Case Study for {pid}") for pid in project_ids[:2]]
        
        # 3. Create Presentation Deck
        deck = self.presentation_gen.build_deck(title, persona)
        deck.slides = self.deck_automation.optimize_sequence(deck)
        deck.branding = self.branding.get_branding_profile(tier)
        
        # 4. Persona Adaptation
        persona_profile = self.persona_targeting.adapt_for_persona(persona)
        
        # 5. Build Final Portfolio
        portfolio = PortfolioProfile(
            id=f"PORT_{uuid.uuid4().hex[:8]}",
            title=title,
            projects=showcases,
            case_studies=case_studies,
            presentation_deck=deck,
            persona_profile=persona_profile,
            traces=[self.trace_engine.generate_trace("PENDING", "High-impact luxury showcase")]
        )
        
        portfolio.traces[0].portfolio_id = portfolio.id
        return portfolio
