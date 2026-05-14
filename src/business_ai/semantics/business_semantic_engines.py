from typing import List, Dict, Any, Optional
from src.business_ai.models.business_models import (
    LeadStatus, LeadPriority, LeadTemperature, ClientTier,
    ProjectCategory, MarketingChannel, CampaignType, CRMStage,
    LeadProfile, ClientPersona, CampaignProfile, BusinessSemanticTrace,
    ProposalSemanticProfile, BrandPositioningProfile, CustomerSegment,
    ConversionIntent
)
import uuid
from datetime import datetime

class MarketingOntologyEngine:
    """Core brain for marketing workflows and terminologies."""
    def get_ontology(self) -> Dict[str, Any]:
        return {
            "channels": [c.value for c in MarketingChannel],
            "campaign_types": [t.value for t in CampaignType],
            "project_categories": [p.value for p in ProjectCategory],
            "client_tiers": [t.value for t in ClientTier]
        }

class CRMSemanticEngine:
    """Understands CRM pipelines and lifecycle stages."""
    def analyze_stage(self, stage: CRMStage) -> Dict[str, Any]:
        stages = {
            CRMStage.INQUIRY: {"priority": "MEDIUM", "focus": "Information Gathering"},
            CRMStage.QUALIFICATION: {"priority": "HIGH", "focus": "Budget & Intent Verification"},
            CRMStage.PROPOSAL: {"priority": "HIGH", "focus": "Value Proposition"},
            CRMStage.NEGOTIATION: {"priority": "CRITICAL", "focus": "Terms & Pricing"},
            CRMStage.ONBOARDING: {"priority": "MEDIUM", "focus": "Relationship Transition"},
            CRMStage.CLOSED_WON: {"priority": "LOW", "focus": "Fulfillment"},
            CRMStage.CLOSED_LOST: {"priority": "LOW", "focus": "Retention Analysis"}
        }
        return stages.get(stage, {"priority": "UNKNOWN", "focus": "General"})

class LeadClassificationEngine:
    """Classifies leads based on priority, temperature, and status."""
    def classify_lead(self, data: Dict[str, Any]) -> LeadProfile:
        budget = data.get("budget", 0)
        category = data.get("category", ProjectCategory.RESIDENTIAL_APARTMENT)
        
        # Priority logic
        priority = LeadPriority.LOW
        if budget > 1000000: priority = LeadPriority.CRITICAL
        elif budget > 500000: priority = LeadPriority.HIGH
        elif budget > 100000: priority = LeadPriority.MEDIUM
        
        # Temperature logic based on engagement
        temp = LeadTemperature.WARM
        if data.get("last_contact_days", 30) < 3: temp = LeadTemperature.HOT
        elif data.get("last_contact_days", 30) > 15: temp = LeadTemperature.COLD

        return LeadProfile(
            id=data.get("id", f"LEAD_{uuid.uuid4().hex[:8]}"),
            name=data.get("name", "Unknown"),
            status=data.get("status", LeadStatus.NEW),
            priority=priority,
            temperature=temp,
            category=category,
            source=data.get("source", MarketingChannel.WEBSITE),
            estimated_budget=budget
        )

class ClientPersonaEngine:
    """Builds semantic profiles for client personas."""
    def analyze_persona(self, lead: LeadProfile) -> ClientPersona:
        tier = ClientTier.STANDARD
        if lead.estimated_budget and lead.estimated_budget > 1000000:
            tier = ClientTier.LUXURY
        elif lead.estimated_budget and lead.estimated_budget > 500000:
            tier = ClientTier.PREMIUM
        elif lead.estimated_budget and lead.estimated_budget < 100000:
            tier = ClientTier.BUDGET

        return ClientPersona(
            id=f"PERSONA_{lead.id}",
            tier=tier,
            category=lead.category,
            budget_behavior="Analytical" if tier == ClientTier.BUDGET else "Value-Driven" if tier == ClientTier.STANDARD else "Experience-Focused",
            urgency_level="HIGH" if lead.temperature == LeadTemperature.HOT else "MEDIUM",
            communication_style="Direct" if lead.category == ProjectCategory.COMMERCIAL_OFFICE else "Visual",
            service_expectations=["Quality", "Timeliness"] if tier != ClientTier.LUXURY else ["Quality", "Exclusivity", "Hyper-Personalization"],
            conversion_probability=0.8 if lead.temperature == LeadTemperature.HOT else 0.4
        )

class CampaignSemanticEngine:
    """Analyzes campaign metadata and targets."""
    def classify_campaign(self, data: Dict[str, Any]) -> CampaignProfile:
        return CampaignProfile(
            id=data.get("id", f"CAMP_{uuid.uuid4().hex[:8]}"),
            name=data.get("name", "Untitled Campaign"),
            type=data.get("type", CampaignType.AWARENESS),
            channel=data.get("channel", MarketingChannel.INSTAGRAM),
            target_tier=data.get("target_tier", ClientTier.STANDARD),
            start_date=data.get("start_date", datetime.now().isoformat()),
            budget=data.get("budget", 0)
        )

class BrandPositioningEngine:
    """Understands market positioning and brand voice."""
    def analyze_positioning(self, tier: ClientTier) -> BrandPositioningProfile:
        voice = {
            ClientTier.BUDGET: "Accessible & Efficient",
            ClientTier.STANDARD: "Professional & Reliable",
            ClientTier.PREMIUM: "Expert & Innovative",
            ClientTier.LUXURY: "Exquisite & Visionary"
        }
        return BrandPositioningProfile(
            id=f"BRAND_{tier.value}",
            market_segment=f"{tier.value} Segment",
            price_point=tier,
            differentiation=["AI-Powered Design", "Predictive Logistics"],
            brand_voice=voice.get(tier, "Professional")
        )

class SalesPipelineEngine:
    """Intelligent tracking of sales stages and pipeline health."""
    def get_pipeline_metrics(self) -> Dict[str, Any]:
        return {
            "stages": [s.value for s in CRMStage],
            "avg_conversion_days": 45,
            "pipeline_velocity": "MEDIUM"
        }

class ProposalSemanticEngine:
    """Generates semantic profiles for project proposals."""
    def analyze_proposal(self, category: ProjectCategory, tier: ClientTier) -> ProposalSemanticProfile:
        return ProposalSemanticProfile(
            id=f"PROP_SEM_{uuid.uuid4().hex[:8]}",
            proposal_type="DESIGN_BUILD" if category != ProjectCategory.RENOVATION else "REMODEL",
            tone="Persuasive & Professional",
            key_value_propositions=["Cost Transparency", "AI Optimization"],
            structure=["Executive Summary", "Project Scope", "Technical Approach", "Financial Plan", "Timeline"]
        )

class MarketingChannelEngine:
    """Categorizes marketing channels and their effectiveness."""
    def get_channel_profiles(self) -> List[Dict[str, Any]]:
        return [
            {"channel": MarketingChannel.INSTAGRAM, "intent": "VISUAL_DISCOVERY", "conversion_rate": 0.05},
            {"channel": MarketingChannel.LINKEDIN, "intent": "PROFESSIONAL_NETWORKING", "conversion_rate": 0.08},
            {"channel": MarketingChannel.REFERRAL, "intent": "TRUSTED_ADVOCACY", "conversion_rate": 0.25}
        ]

class BusinessWorkflowEngine:
    """Models business workflows and communication intents."""
    def analyze_intent(self, text: str) -> str:
        text = text.lower()
        if "budget" in text or "cost" in text or "price" in text: return "FINANCIAL_INQUIRY"
        if "when" in text or "time" in text or "duration" in text: return "TIMELINE_INQUIRY"
        if "design" in text or "style" in text: return "AESTHETIC_INQUIRY"
        return "GENERAL_INQUIRY"

class ConversionIntentEngine:
    """Detects conversion signals and intent scores."""
    def detect_intent(self, lead_id: str, signals: List[str]) -> ConversionIntent:
        score = len(signals) * 0.2
        return ConversionIntent(
            lead_id=lead_id,
            intent_score=min(score, 1.0),
            detected_signals=signals,
            recommended_action="SCHEDULE_MEETING" if score > 0.6 else "FOLLOW_UP_CONTENT"
        )

class CustomerSegmentationEngine:
    """Segments customers based on behavior and criteria."""
    def segment_leads(self, leads: List[LeadProfile]) -> List[CustomerSegment]:
        return [
            CustomerSegment(id="SEG_LUX", name="Luxury Enthusiasts", criteria={"tier": "LUXURY"}, total_leads=len([l for l in leads if l.priority == LeadPriority.CRITICAL])),
            CustomerSegment(id="SEG_COMM", name="Commercial Partners", criteria={"category": "COMMERCIAL_OFFICE"}, total_leads=len([l for l in leads if l.category == ProjectCategory.COMMERCIAL_OFFICE]))
        ]

class BusinessTraceEngine:
    """Generates explainable traces for business decisions."""
    def generate_trace(self, action: str, subject_id: str, logic: List[str], semantics: List[str]) -> BusinessSemanticTrace:
        return BusinessSemanticTrace(
            id=f"BTRACE_{uuid.uuid4().hex[:8]}",
            action=action,
            subject_id=subject_id,
            logic_chain=logic,
            involved_semantics=semantics
        )

class BusinessSemanticOrchestrator:
    """Master orchestrator for business and marketing semantics."""
    def __init__(self):
        self.ontology = MarketingOntologyEngine()
        self.crm = CRMSemanticEngine()
        self.lead_classifier = LeadClassificationEngine()
        self.persona_engine = ClientPersonaEngine()
        self.campaign_engine = CampaignSemanticEngine()
        self.brand_engine = BrandPositioningEngine()
        self.pipeline_engine = SalesPipelineEngine()
        self.proposal_engine = ProposalSemanticEngine()
        self.channel_engine = MarketingChannelEngine()
        self.workflow_engine = BusinessWorkflowEngine()
        self.intent_engine = ConversionIntentEngine()
        self.segment_engine = CustomerSegmentationEngine()
        self.trace_engine = BusinessTraceEngine()

    def analyze_business_context(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Comprehensive analysis of business context."""
        lead = self.lead_classifier.classify_lead(data)
        persona = self.persona_engine.analyze_persona(lead)
        stage_info = self.crm.analyze_stage(data.get("stage", CRMStage.INQUIRY))
        intent = self.workflow_engine.analyze_intent(data.get("communication", ""))
        
        logic = [
            f"Classified lead {lead.id} as {lead.priority.value} priority.",
            f"Determined client tier as {persona.tier.value}.",
            f"Detected {intent} intent from communication.",
            f"Analyzed CRM stage {data.get('stage', 'INQUIRY')} for focus area."
        ]
        
        trace = self.trace_engine.generate_trace(
            action="ANALYZE_BUSINESS_CONTEXT",
            subject_id=lead.id,
            logic=logic,
            semantics=["LEAD", "PERSONA", "CRM", "INTENT"]
        )
        
        return {
            "lead": lead.model_dump(),
            "persona": persona.model_dump(),
            "stage_info": stage_info,
            "intent": intent,
            "trace": trace.model_dump()
        }
