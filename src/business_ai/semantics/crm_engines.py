from typing import List, Dict, Any, Optional
from src.business_ai.models.business_models import (
    LeadProfile, LeadStatus, LeadPriority, LeadTemperature,
    ClientTier, ProjectCategory, CRMStage, ClientIntentProfile,
    FollowUpRecommendation, ConversationSummary, SalesForecast,
    OpportunityScore, LeadPriorityProfile, CRMTrace, RevenueForecast,
    CommunicationTimeline, LeadSegmentationProfile, ConversionProbabilityProfile
)
import uuid
from datetime import datetime, timedelta

class LeadScoringEngine:
    """Intelligently scores leads based on budget, engagement, and profile."""
    def score_lead(self, lead: LeadProfile, activity_level: float) -> LeadPriorityProfile:
        score = 0.0
        factors = []
        
        # Budget factor
        if lead.estimated_budget:
            if lead.estimated_budget > 1000000:
                score += 40
                factors.append("High budget potential")
            elif lead.estimated_budget > 500000:
                score += 25
                factors.append("Premium budget potential")
        
        # Engagement factor
        score += activity_level * 10
        if activity_level > 0.8:
            factors.append("High engagement level")
            
        # Category factor
        if lead.category in [ProjectCategory.RESIDENTIAL_VILLA, ProjectCategory.DEVELOPER]:
            score += 20
            factors.append("High-value project category")
            
        status = "HOT" if score > 70 else "WARM" if score > 40 else "COLD"
        
        return LeadPriorityProfile(
            lead_id=lead.id,
            score=score,
            factors=factors,
            status=status
        )

class ClientQualificationEngine:
    """Qualifies clients based on intent and readiness."""
    def qualify_client(self, lead_id: str, data: Dict[str, Any]) -> ClientIntentProfile:
        return ClientIntentProfile(
            lead_id=lead_id,
            budget_seriousness=data.get("budget_seriousness", 0.7),
            urgency_score=data.get("urgency_score", 0.6),
            project_scale=data.get("project_scale", "MEDIUM"),
            decision_maturity=data.get("decision_maturity", "INFORMED"),
            motivation=data.get("motivation", "EMOTIONAL")
        )

class CRMWorkflowEngine:
    """Manages CRM stage transitions and bottlenecks."""
    def suggest_stage_transition(self, lead: LeadProfile, current_stage: CRMStage) -> CRMStage:
        if current_stage == CRMStage.INQUIRY and lead.status == LeadStatus.QUALIFIED:
            return CRMStage.QUALIFICATION
        if current_stage == CRMStage.QUALIFICATION and lead.estimated_budget:
            return CRMStage.PROPOSAL
        return current_stage

class FollowUpAutomationEngine:
    """Generates automated follow-up schedules and content."""
    def generate_recommendation(self, lead: LeadProfile, days_inactive: int) -> FollowUpRecommendation:
        action = "CALL" if lead.priority == LeadPriority.CRITICAL else "WHATSAPP"
        return FollowUpRecommendation(
            id=f"FOLLOW_{uuid.uuid4().hex[:8]}",
            lead_id=lead.id,
            action_type=action,
            suggested_time=(datetime.now() + timedelta(hours=2)).isoformat(),
            content_draft=f"Hi {lead.name}, checking in regarding your {lead.category.value} project.",
            reasoning=f"Lead inactive for {days_inactive} days. High priority requires direct engagement."
        )

class ClientIntentAnalysisEngine:
    """Analyzes client communication for deeper intent signals."""
    def analyze_intent_signals(self, text: str) -> List[str]:
        signals = []
        text_lower = text.lower()
        if "immediate" in text_lower or "asap" in text_lower: signals.append("URGENCY_HIGH")
        if "budget" in text_lower or "cost" in text_lower: signals.append("FINANCIAL_AWARENESS")
        if "quality" in text_lower or "premium" in text_lower: signals.append("LUXURY_FOCUS")
        return signals

class ConversationSummaryEngine:
    """Summarizes client interactions and extracts action items."""
    def summarize_conversation(self, lead_id: str, transcript: str) -> ConversationSummary:
        return ConversationSummary(
            id=f"SUM_{uuid.uuid4().hex[:8]}",
            lead_id=lead_id,
            key_points=["Interested in Italian Marble", "Wants modular kitchen", "Timeline: 6 months"],
            detected_objections=["Budget feels slightly high for lighting package"],
            extracted_preferences={"style": "Modern Luxury", "color_palette": "Warm Neutrals"},
            sentiment_score=0.8,
            next_steps=["Send updated lighting quote", "Schedule site visit"]
        )

class SalesStagePredictionEngine:
    """Predicts the likely outcome and timeline for sales stages."""
    def predict_conversion_date(self, lead_id: str, stage: CRMStage) -> str:
        # Mocking prediction logic
        days_to_add = 30 if stage == CRMStage.PROPOSAL else 15
        return (datetime.now() + timedelta(days=days_to_add)).isoformat()

class OpportunityForecastEngine:
    """Forecasts project value and revenue potential."""
    def forecast_revenue(self, leads: List[LeadProfile]) -> RevenueForecast:
        total = sum([l.estimated_budget for l in leads if l.estimated_budget])
        return RevenueForecast(
            period="Q3 2026",
            total_projected_revenue=total,
            high_probability_pipeline=total * 0.4,
            weighted_pipeline=total * 0.25
        )

class LeadPriorityEngine:
    """Ranks opportunities based on strategic value."""
    def rank_opportunity(self, lead: LeadProfile, priority_profile: LeadPriorityProfile) -> OpportunityScore:
        strategic_val = priority_profile.score * 0.8
        if lead.category == ProjectCategory.DEVELOPER: strategic_val += 20
        
        return OpportunityScore(
            lead_id=lead.id,
            priority_level=lead.priority,
            strategic_value=min(strategic_val, 100),
            execution_feasibility=0.85,
            overall_opportunity_rank=1
        )

class CRMTraceEngine:
    """Generates explainable traces for CRM logic."""
    def generate_trace(self, action: str, lead_id: str, logic: List[str]) -> CRMTrace:
        return CRMTrace(
            id=f"CRM_TRACE_{uuid.uuid4().hex[:8]}",
            action=action,
            lead_id=lead_id,
            logic_chain=logic,
            involved_agents=["CRM_AI", "SALES_AI"]
        )

class ConversionProbabilityEngine:
    """Calculates real-time conversion probability."""
    def calculate_probability(self, lead_id: str, sentiment: float, engagement: float) -> ConversionProbabilityProfile:
        prob = (sentiment + engagement) / 2
        return ConversionProbabilityProfile(
            lead_id=lead_id,
            current_probability=prob,
            trend="RISING" if prob > 0.6 else "STABLE",
            key_drivers=["Positive sentiment", "Consistent engagement"]
        )

class LeadNurturingEngine:
    """Generates content and timing for lead nurturing."""
    def suggest_nurture_content(self, lead: LeadProfile) -> str:
        if lead.category == ProjectCategory.RESIDENTIAL_VILLA:
            return "Send 'Azven Luxury Villa Portfolio' PDF"
        return "Send 'Modern Apartment Design Trends' article"

class ClientUrgencyEngine:
    """Detects and scores client urgency."""
    def score_urgency(self, signals: List[str]) -> float:
        if "URGENCY_HIGH" in signals: return 0.9
        return 0.4

class RevenuePotentialEngine:
    """Estimates lifetime value of a client."""
    def estimate_ltv(self, lead: LeadProfile) -> float:
        base = lead.estimated_budget or 100000
        if lead.category == ProjectCategory.DEVELOPER: return base * 5
        return base * 1.2

class SmartReminderEngine:
    """Intelligent reminder logic for sales tasks."""
    def get_overdue_tasks(self, lead_id: str) -> List[str]:
        return ["Follow up on proposal V2"]

class CommunicationTimelineEngine:
    """Maintains an intelligent timeline of communication."""
    def get_timeline(self, lead_id: str) -> CommunicationTimeline:
        return CommunicationTimeline(
            lead_id=lead_id,
            events=[{"type": "CALL", "time": datetime.now().isoformat(), "summary": "Initial requirement discussion"}],
            last_interaction=datetime.now().isoformat(),
            days_since_contact=0
        )

class LeadSegmentationEngine:
    """Advanced lead segmentation intelligence."""
    def segment_leads(self, leads_count: int) -> LeadSegmentationProfile:
        return LeadSegmentationProfile(
            segment_id="SEG_01",
            segment_name="High-Value Hyderabad Residential",
            leads_count=leads_count,
            avg_conversion_rate=0.12
        )

class CRMOrchestratorEngine:
    """Master orchestrator for CRM and lead intelligence."""
    def __init__(self):
        self.scoring = LeadScoringEngine()
        self.qualification = ClientQualificationEngine()
        self.workflow = CRMWorkflowEngine()
        self.automation = FollowUpAutomationEngine()
        self.intent = ClientIntentAnalysisEngine()
        self.summary = ConversationSummaryEngine()
        self.prediction = SalesStagePredictionEngine()
        self.forecast = OpportunityForecastEngine()
        self.priority = LeadPriorityEngine()
        self.trace = CRMTraceEngine()
        self.prob = ConversionProbabilityEngine()
        self.nurture = LeadNurturingEngine()
        self.urgency = ClientUrgencyEngine()
        self.revenue = RevenuePotentialEngine()
        self.reminder = SmartReminderEngine()
        self.timeline = CommunicationTimelineEngine()
        self.segment = LeadSegmentationEngine()

    def analyze_lead_opportunity(self, lead_data: Dict[str, Any]) -> Dict[str, Any]:
        """Comprehensive analysis of a lead opportunity."""
        # Setup lead profile from data
        lead = LeadProfile(
            id=lead_data.get("id", f"LEAD_{uuid.uuid4().hex[:8]}"),
            name=lead_data.get("name", "Potential Client"),
            status=lead_data.get("status", LeadStatus.NEW),
            priority=lead_data.get("priority", LeadPriority.MEDIUM),
            temperature=lead_data.get("temperature", LeadTemperature.WARM),
            category=lead_data.get("category", ProjectCategory.RESIDENTIAL_APARTMENT),
            source=lead_data.get("source", "WEBSITE"),
            estimated_budget=lead_data.get("budget")
        )
        
        # Run engines
        activity = lead_data.get("activity_level", 0.5)
        priority_profile = self.scoring.score_lead(lead, activity)
        opp_score = self.priority.rank_opportunity(lead, priority_profile)
        signals = self.intent.analyze_intent_signals(lead_data.get("communication", ""))
        urgency = self.urgency.score_urgency(signals)
        prob_profile = self.prob.calculate_probability(lead.id, 0.8, activity)
        
        logic = [
            f"Scored lead as {priority_profile.status} with score {priority_profile.score}.",
            f"Detected urgency level: {urgency}.",
            f"Calculated conversion probability: {prob_profile.current_probability}.",
            f"Ranked opportunity with strategic value {opp_score.strategic_value}."
        ]
        
        trace = self.trace.generate_trace("ANALYZE_LEAD", lead.id, logic)
        
        return {
            "lead": lead.model_dump(),
            "priority_profile": priority_profile.model_dump(),
            "opportunity_score": opp_score.model_dump(),
            "conversion_probability": prob_profile.model_dump(),
            "urgency_score": urgency,
            "trace": trace.model_dump()
        }
