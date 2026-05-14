from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime

class LeadStatus(str, Enum):
    NEW = "NEW"
    QUALIFIED = "QUALIFIED"
    CONTACTED = "CONTACTED"
    NEGOTIATING = "NEGOTIATING"
    CONVERTED = "CONVERTED"
    LOST = "LOST"

class LeadPriority(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

class LeadTemperature(str, Enum):
    COLD = "COLD"
    WARM = "WARM"
    HOT = "HOT"

class ClientTier(str, Enum):
    BUDGET = "BUDGET"
    STANDARD = "STANDARD"
    PREMIUM = "PREMIUM"
    LUXURY = "LUXURY"

class ProjectCategory(str, Enum):
    RESIDENTIAL_APARTMENT = "RESIDENTIAL_APARTMENT"
    RESIDENTIAL_VILLA = "RESIDENTIAL_VILLA"
    COMMERCIAL_OFFICE = "COMMERCIAL_OFFICE"
    RETAIL = "RETAIL"
    HOSPITALITY = "HOSPITALITY"
    RENOVATION = "RENOVATION"
    DEVELOPER = "DEVELOPER"

class MarketingChannel(str, Enum):
    INSTAGRAM = "INSTAGRAM"
    FACEBOOK = "FACEBOOK"
    LINKEDIN = "LINKEDIN"
    YOUTUBE = "YOUTUBE"
    WHATSAPP = "WHATSAPP"
    GOOGLE_ADS = "GOOGLE_ADS"
    REFERRAL = "REFERRAL"
    WEBSITE = "WEBSITE"

class CampaignType(str, Enum):
    BRANDING = "BRANDING"
    LEAD_GEN = "LEAD_GEN"
    AWARENESS = "AWARENESS"
    CONVERSION = "CONVERSION"
    SHOWCASE = "SHOWCASE"
    SEASONAL = "SEASONAL"

class CRMStage(str, Enum):
    INQUIRY = "INQUIRY"
    QUALIFICATION = "QUALIFICATION"
    PROPOSAL = "PROPOSAL"
    NEGOTIATION = "NEGOTIATION"
    ONBOARDING = "ONBOARDING"
    CLOSED_WON = "CLOSED_WON"
    CLOSED_LOST = "CLOSED_LOST"

class LeadProfile(BaseModel):
    id: str
    name: str
    status: LeadStatus
    priority: LeadPriority
    temperature: LeadTemperature
    category: ProjectCategory
    source: MarketingChannel
    estimated_budget: Optional[float] = None
    created_at: str = Field(default_factory=lambda: datetime.now().isoformat())

class ClientPersona(BaseModel):
    id: str
    tier: ClientTier
    category: ProjectCategory
    budget_behavior: str
    urgency_level: str
    communication_style: str
    service_expectations: List[str]
    conversion_probability: float

class CampaignProfile(BaseModel):
    id: str
    name: str
    type: CampaignType
    channel: MarketingChannel
    target_tier: ClientTier
    start_date: str
    end_date: Optional[str] = None
    budget: float
    goals: List[str] = []
    status: str = "DRAFT" # DRAFT, ACTIVE, COMPLETED, PAUSED

class SocialMediaPost(BaseModel):
    id: str
    campaign_id: str
    platform: MarketingChannel
    headline: str
    content_body: str
    hashtags: List[str]
    cta: str
    scheduled_time: str
    media_type: str # IMAGE, VIDEO, REEL, CAROUSEL

class CaptionProfile(BaseModel):
    id: str
    tone: str # LUXURY, PROFESSIONAL, EMOTIONAL, MINIMALIST
    hook: str
    body: str
    hashtags: List[str]
    cta: str

class HashtagRecommendation(BaseModel):
    tag: str
    relevance_score: float
    engagement_potential: float
    category: str # LOCAL, NICHE, BRAND, TRENDING

class AudienceTargetProfile(BaseModel):
    id: str
    segment_name: str
    demographics: Dict[str, Any]
    interests: List[str]
    platform_suitability: Dict[MarketingChannel, float]
    conversion_probability: float

class EngagementForecast(BaseModel):
    campaign_id: str
    estimated_reach: int
    engagement_rate: float
    conversion_estimate: int
    confidence_score: float
    risk_factors: List[str]

class CampaignAnalytics(BaseModel):
    campaign_id: str
    impressions: int
    clicks: int
    conversions: int
    spend: float
    roi: float
    top_performing_posts: List[str]

class MarketingTrace(BaseModel):
    id: str
    action: str
    subject_id: str
    logic_chain: List[str]
    involved_platforms: List[MarketingChannel]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class PlatformContentVariant(BaseModel):
    platform: MarketingChannel
    adapted_headline: str
    adapted_body: str
    optimized_hashtags: List[str]

class CampaignSchedule(BaseModel):
    id: str
    campaign_id: str
    posts: List[SocialMediaPost]
    frequency: str # DAILY, WEEKLY, CUSTOM
    best_posting_windows: Dict[MarketingChannel, List[str]]

class CTARecommendation(BaseModel):
    text: str
    intent: str # LEAD_GEN, AWARENESS, DIRECT_CONTACT
    effectiveness_score: float

class CampaignPerformanceScore(BaseModel):
    campaign_id: str
    overall_score: float # 0-100
    sub_scores: Dict[str, float] # ENGAGEMENT, REACH, ROI, BRAND_ALIGNMENT

class BusinessSemanticTrace(BaseModel):
    id: str
    action: str
    subject_id: str
    logic_chain: List[str]
    involved_semantics: List[str]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class ProposalSemanticProfile(BaseModel):
    id: str
    proposal_type: str
    tone: str
    key_value_propositions: List[str]
    structure: List[str]

class BrandPositioningProfile(BaseModel):
    id: str
    market_segment: str
    price_point: ClientTier
    differentiation: List[str]
    brand_voice: str

class CustomerSegment(BaseModel):
    id: str
    name: str
    criteria: Dict[str, Any]
    total_leads: int

class ConversionIntent(BaseModel):
    lead_id: str
    intent_score: float
    detected_signals: List[str]
    recommended_action: str

class ClientIntentProfile(BaseModel):
    lead_id: str
    budget_seriousness: float # 0-1
    urgency_score: float # 0-1
    project_scale: str # SMALL, MEDIUM, LARGE, MEGA
    decision_maturity: str # EXPLORATORY, INFORMED, READY
    motivation: str # EMOTIONAL, FUNCTIONAL, INVESTMENT

class FollowUpRecommendation(BaseModel):
    id: str
    lead_id: str
    action_type: str # CALL, EMAIL, WHATSAPP, MEETING
    suggested_time: str
    content_draft: str
    reasoning: str

class ConversationSummary(BaseModel):
    id: str
    lead_id: str
    key_points: List[str]
    detected_objections: List[str]
    extracted_preferences: Dict[str, Any]
    sentiment_score: float # -1 to 1
    next_steps: List[str]

class SalesForecast(BaseModel):
    lead_id: str
    close_probability: float
    projected_revenue: float
    estimated_conversion_date: str
    churn_risk: float

class OpportunityScore(BaseModel):
    lead_id: str
    priority_level: LeadPriority
    strategic_value: float # 0-100
    execution_feasibility: float # 0-1
    overall_opportunity_rank: int

class LeadPriorityProfile(BaseModel):
    lead_id: str
    score: float
    factors: List[str]
    status: str # HOT, WARM, COLD

class CRMTrace(BaseModel):
    id: str
    action: str
    lead_id: str
    logic_chain: List[str]
    involved_agents: List[str]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class RevenueForecast(BaseModel):
    period: str
    total_projected_revenue: float
    high_probability_pipeline: float
    weighted_pipeline: float

class CommunicationTimeline(BaseModel):
    lead_id: str
    events: List[Dict[str, Any]]
    last_interaction: str
    days_since_contact: int

class LeadSegmentationProfile(BaseModel):
    segment_id: str
    segment_name: str
    leads_count: int
    avg_conversion_rate: float

class ConversionProbabilityProfile(BaseModel):
    lead_id: str
    current_probability: float
    trend: str # RISING, STABLE, FALLING
    key_drivers: List[str]

# ============================================================
# PHASE 28.4 — Proposal & Quotation Models
# ============================================================

class ProposalStatus(str, Enum):
    DRAFT = "DRAFT"
    SENT = "SENT"
    REVIEWED = "REVIEWED"
    REVISED = "REVISED"
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"
    EXPIRED = "EXPIRED"

class ProposalSection(BaseModel):
    title: str
    content: str
    order: int
    is_optional: bool = False

class BOQPricingSummary(BaseModel):
    category: str
    material_cost: float
    labor_cost: float
    markup: float
    total: float
    items_count: int

class PaymentMilestone(BaseModel):
    id: str
    name: str
    percentage: float
    amount: float
    trigger_event: str # e.g., "BOOKING", "PROCUREMENT", "EXECUTION_START"
    is_paid: bool = False

class ContractSummary(BaseModel):
    inclusions: List[str]
    exclusions: List[str]
    warranties: List[str]
    client_obligations: List[str]
    validity_period: str
    payment_terms_summary: str

class PricingNarrative(BaseModel):
    id: str
    factors: List[str]
    premium_impact_explanation: str
    regional_variance_note: Optional[str] = None
    transparency_statement: str

class ProposalVersion(BaseModel):
    version_id: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())
    changes_summary: str
    total_price: float
    author: str

class ProposalTrace(BaseModel):
    id: str
    proposal_id: str
    logic_chain: List[str]
    pricing_rationale: str
    adaptation_reason: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class ExecutiveSummary(BaseModel):
    project_vision: str
    key_deliverables: List[str]
    investment_overview: str
    timeline_summary: str

class ScopeDefinition(BaseModel):
    id: str
    major_tasks: List[str]
    detailed_scope: Dict[str, List[str]]
    boundary_conditions: List[str]

class DiscountProfile(BaseModel):
    name: str
    percentage: float
    amount: float
    reason: str
    is_applied: bool = False

class QuotationProfile(BaseModel):
    id: str
    proposal_id: str
    boq_summaries: List[BOQPricingSummary]
    total_material_cost: float
    total_labor_cost: float
    total_markup: float
    subtotal: float
    discounts: List[DiscountProfile]
    total_final: float
    currency: str = "INR"

class ProposalRecommendation(BaseModel):
    id: str
    type: str # UPGRADE, PHASED, BUNDLE
    description: str
    impact_on_budget: float
    benefit_to_client: str

class ProposalProfile(BaseModel):
    id: str
    lead_id: str
    project_id: str
    status: ProposalStatus
    version: str
    sections: List[ProposalSection]
    quotation: QuotationProfile
    milestones: List[PaymentMilestone]
    contract_summary: ContractSummary
    executive_summary: ExecutiveSummary
    scope: ScopeDefinition
    recommendations: List[ProposalRecommendation]
    pricing_narrative: PricingNarrative
    created_at: str = Field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = Field(default_factory=lambda: datetime.now().isoformat())

class ProposalComparison(BaseModel):
    original_proposal_id: str
    revised_proposal_id: str
    price_difference: float
    scope_changes: List[str]
    milestone_changes: List[str]
    comparison_summary: str

# ============================================================
# PHASE 28.5 — Portfolio & Presentation Models
# ============================================================

class ProjectCategoryProfile(BaseModel):
    luxury_level: str
    project_type: str
    execution_complexity: str
    design_style: str
    client_segment: str
    budget_range: str
    completion_quality: str
    transformation_impact: str

class BeforeAfterNarrative(BaseModel):
    id: str
    before_description: str
    after_description: str
    transformation_highlights: List[str]
    emotional_impact: str
    value_add: str

class CaseStudyProfile(BaseModel):
    id: str
    title: str
    client_pain_points: List[str]
    design_goals: List[str]
    execution_challenges: List[str]
    procurement_decisions: List[str]
    optimization_logic: str
    final_impact_narrative: str
    narrative: BeforeAfterNarrative

class BrandingProfile(BaseModel):
    tone: str
    styling: str
    hierarchy_priority: str
    typography_recs: List[str]
    layout_structure: str

class PersonaTargetingProfile(BaseModel):
    persona_type: str
    tone_adaptation: str
    emphasis_areas: List[str]
    detail_depth: str
    pricing_visibility: str

class VisualHierarchyProfile(BaseModel):
    layout_type: str
    focal_point: str
    balance_score: float
    readability_rating: str

class ShowcaseOptimizationProfile(BaseModel):
    selection_logic: str
    image_sequence: List[str]
    highlight_narratives: List[str]

class SlideStructure(BaseModel):
    id: str
    title: str
    content_summary: str
    visual_layout: str
    order: int
    is_executive: bool = False

class PresentationDeck(BaseModel):
    id: str
    title: str
    target_persona: str
    slides: List[SlideStructure]
    branding: BrandingProfile
    sequencing_logic: str

class PortfolioTrace(BaseModel):
    id: str
    portfolio_id: str
    highlight_reason: str
    ordering_logic: str
    persona_adaptation_reason: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class StorytellingSequence(BaseModel):
    id: str
    narrative_arc: str
    hooks: List[str]
    progression_steps: List[str]
    conclusion: str

class PresentationRecommendation(BaseModel):
    id: str
    type: str
    suggestion: str
    impact: str

class ProjectShowcase(BaseModel):
    id: str
    project_id: str
    category_profile: ProjectCategoryProfile
    showcase_narrative: str
    before_after: Optional[BeforeAfterNarrative] = None
    visual_highlights: List[str]

class PortfolioProfile(BaseModel):
    id: str
    title: str
    projects: List[ProjectShowcase]
    case_studies: List[CaseStudyProfile]
    presentation_deck: PresentationDeck
    persona_profile: PersonaTargetingProfile
    traces: List[PortfolioTrace]
    created_at: str = Field(default_factory=lambda: datetime.now().isoformat())
    updated_at: str = Field(default_factory=lambda: datetime.now().isoformat())

# ============================================================
# PHASE 28.6 — Business Analytics Models
# ============================================================

class BusinessHealthStatus(str, Enum):
    STABLE = "STABLE"
    GROWING = "GROWING"
    WARNING = "WARNING"
    CRITICAL = "CRITICAL"
    HIGH_GROWTH = "HIGH_GROWTH"

class ConversionAnalyticsProfile(BaseModel):
    lead_to_client_rate: float
    campaign_efficiency: float
    proposal_acceptance_rate: float
    avg_conversion_days: float
    high_performing_channels: List[str]
    conversion_loss_reasons: Dict[str, int]

class CampaignROIProfile(BaseModel):
    campaign_id: str
    roi_multiple: float
    cost_per_lead: float
    cost_per_conversion: float
    ad_spend: float
    revenue_generated: float
    engagement_score: float

class RevenueTrendProfile(BaseModel):
    period: str # e.g., "Q2-2026"
    actual_revenue: float
    projected_revenue: float
    growth_rate: float
    category_breakdown: Dict[str, float]

class FunnelAnalysisProfile(BaseModel):
    stage_drop_offs: Dict[str, float]
    bottleneck_stages: List[str]
    avg_dwell_time: Dict[str, float]
    leakage_points: List[str]

class BusinessKPIProfile(BaseModel):
    avg_deal_size: float
    sales_velocity: float
    acquisition_cost: float
    retention_potential: float
    operational_efficiency_score: float

class GrowthForecastProfile(BaseModel):
    scaling_potential: float
    hiring_needs: List[str]
    market_expansion_zones: List[str]
    capacity_risk_score: float

class PipelineHealthProfile(BaseModel):
    total_pipeline_value: float
    weighted_pipeline_value: float
    stagnant_leads_count: int
    health_score: float

class BusinessHealthScore(BaseModel):
    overall_score: float
    status: BusinessHealthStatus
    sub_scores: Dict[str, float] # e.g., {"CRM": 0.85, "Marketing": 0.7}
    trends: Dict[str, str] # e.g., {"Revenue": "RISING"}

class SalesAnomalyProfile(BaseModel):
    id: str
    type: str
    severity: str # LOW, MEDIUM, HIGH
    description: str
    detected_at: str = Field(default_factory=lambda: datetime.now().isoformat())

class ConversionRecommendation(BaseModel):
    id: str
    target_area: str
    suggestion: str
    expected_impact: str
    priority: str

class ExecutiveAnalyticsSummary(BaseModel):
    health_status: BusinessHealthStatus
    top_metrics: Dict[str, Any]
    critical_alerts: List[str]
    growth_outlook: str

class AnalyticsTrace(BaseModel):
    id: str
    metric_id: str
    logic_chain: List[str]
    data_sources: List[str]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

# ============================================================
# PHASE 28.7 — Automated Communication Intelligence Models
# ============================================================

class CommunicationChannel(str, Enum):
    EMAIL = "EMAIL"
    WHATSAPP = "WHATSAPP"
    SMS = "SMS"
    MEETING = "MEETING"
    CALL = "CALL"
    PORTAL = "PORTAL"

class CommunicationTone(str, Enum):
    PROFESSIONAL = "PROFESSIONAL"
    FRIENDLY = "FRIENDLY"
    URGENT = "URGENT"
    EMPATHETIC = "EMPATHETIC"
    LUXURY = "LUXURY"
    CONCISE = "CONCISE"

class CommunicationIntent(str, Enum):
    FOLLOW_UP = "FOLLOW_UP"
    PROPOSAL_SHARE = "PROPOSAL_SHARE"
    MEETING_SUMMARY = "MEETING_SUMMARY"
    STATUS_UPDATE = "STATUS_UPDATE"
    REMINDER = "REMINDER"
    ESCALATION = "ESCALATION"
    NURTURING = "NURTURING"
    ONBOARDING = "ONBOARDING"

class EmailDraft(BaseModel):
    id: str
    subject: str
    body: str
    recipient: str
    tone: CommunicationTone
    attachments: List[str] = []
    generated_at: str = Field(default_factory=lambda: datetime.now().isoformat())

class WhatsAppMessage(BaseModel):
    id: str
    content: str
    recipient_phone: str
    is_template: bool = False
    language: str = "en"
    tone: CommunicationTone

class MeetingSummary(BaseModel):
    id: str
    meeting_id: str
    transcript_summary: str
    key_decisions: List[str]
    action_items: List[Dict[str, Any]]
    sentiment_overview: float
    detected_mood: str
    duration_minutes: int

class CommunicationSchedule(BaseModel):
    id: str
    lead_id: str
    channel: CommunicationChannel
    scheduled_time: str
    intent: CommunicationIntent
    priority: str # LOW, MEDIUM, HIGH, CRITICAL

class MultiLanguageContent(BaseModel):
    id: str
    original_text: str
    source_language: str
    target_languages: Dict[str, str] # e.g., {"hi": "Translated text", "te": "..."}

class ClientEngagementProfile(BaseModel):
    lead_id: str
    engagement_score: float # 0-100
    last_interaction_type: CommunicationChannel
    response_velocity: float # hours
    preferred_channel: CommunicationChannel
    unsubscribed: bool = False

class CommunicationTrace(BaseModel):
    id: str
    action: str
    subject_id: str
    logic_chain: List[str]
    personalization_factors: List[str]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class EscalationAlert(BaseModel):
    id: str
    lead_id: str
    reason: str
    severity: str # MEDIUM, HIGH, CRITICAL
    detected_at: str = Field(default_factory=lambda: datetime.now().isoformat())

class CommunicationReminder(BaseModel):
    id: str
    lead_id: str
    task_description: str
    deadline: str
    is_automated: bool = True

class ConversationMemory(BaseModel):
    lead_id: str
    past_topics: List[str]
    recurrent_objections: List[str]
    personal_preferences: Dict[str, Any]
    shared_history_summary: str

class CommunicationOrchestrationProfile(BaseModel):
    lead_id: str
    next_recommended_action: CommunicationIntent
    best_time_to_contact: str
    optimal_channel: CommunicationChannel
    tone_strategy: CommunicationTone
    probability_of_response: float

# ============================================================
# PHASE 28.8 — Real-Time Business Intelligence Models
# ============================================================

class BusinessEventType(str, Enum):
    CRM_EVENT = "CRM_EVENT"
    CAMPAIGN_EVENT = "CAMPAIGN_EVENT"
    REVENUE_EVENT = "REVENUE_EVENT"
    COMMUNICATION_EVENT = "COMMUNICATION_EVENT"
    PROPOSAL_EVENT = "PROPOSAL_EVENT"
    ANOMALY_DETECTED = "ANOMALY_DETECTED"
    EXECUTIVE_ALERT = "EXECUTIVE_ALERT"
    KPI_UPDATE = "KPI_UPDATE"
    HEALTH_UPDATE = "HEALTH_UPDATE"

class LiveCRMEventProfile(BaseModel):
    id: str
    lead_id: str
    event_type: str # LEAD_CREATED, STAGE_TRANSITION, PROPOSAL_ACCEPTED, INACTIVITY_TRIGGER
    description: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())
    impact_score: float # 0-1

class RealtimeCampaignAnalyticsProfile(BaseModel):
    campaign_id: str
    active_clicks: int
    live_conversions: int
    spend_velocity: float
    engagement_spike_detected: bool
    platform_performance: Dict[str, float]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class LeadEventProfile(BaseModel):
    lead_id: str
    action: str
    channel: Optional[MarketingChannel] = None
    value: Optional[float] = None
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class LiveConversionProfile(BaseModel):
    period: str # e.g., "LIVE_HOUR"
    conversions_count: int
    conversion_rate: float
    trend: str # RISING, STABLE, FALLING
    last_conversion_at: str

class DynamicPriorityProfile(BaseModel):
    subject_id: str
    subject_type: str # LEAD, PROPOSAL, CAMPAIGN
    old_priority: str
    new_priority: str
    reasoning: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class RealtimeCommunicationProfile(BaseModel):
    lead_id: str
    channel: CommunicationChannel
    direction: str # INBOUND, OUTBOUND
    sentiment: float
    response_time_seconds: Optional[int] = None
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class CampaignAlertProfile(BaseModel):
    id: str
    campaign_id: str
    alert_type: str # PERFORMANCE_SPIKE, BUDGET_EXHAUSTED, CONVERSION_DROP
    severity: str # LOW, MEDIUM, HIGH, CRITICAL
    message: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class LiveBusinessDashboardProfile(BaseModel):
    active_leads: int
    open_proposals_value: float
    today_revenue: float
    active_campaigns_count: int
    global_health_score: float
    last_updated: str = Field(default_factory=lambda: datetime.now().isoformat())

class KPIPropagationProfile(BaseModel):
    kpi_name: str
    old_value: float
    new_value: float
    change_percentage: float
    logic_chain: List[str]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class BusinessEventStreamProfile(BaseModel):
    id: str
    event_type: BusinessEventType
    payload: Dict[str, Any]
    trace_id: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class ExecutiveAlertProfile(BaseModel):
    id: str
    title: str
    description: str
    severity: str # MEDIUM, HIGH, CRITICAL, EXECUTIVE-ATTENTION
    required_action: str
    deadline: Optional[str] = None
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class LiveRevenueProfile(BaseModel):
    projected_today: float
    actual_today: float
    variance: float
    top_contributing_leads: List[str]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class RealtimeAnomalyProfile(BaseModel):
    id: str
    source: str # CRM, MARKETING, ANALYTICS
    anomaly_type: str
    deviation_score: float
    description: str
    impact: str
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class BusinessRealtimeTrace(BaseModel):
    id: str
    event_id: str
    logic_chain: List[str]
    involved_engines: List[str]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class LiveBusinessHealthProfile(BaseModel):
    overall_status: BusinessHealthStatus
    health_score: float # 0-100
    segment_health: Dict[str, float] # e.g., {"CRM": 85, "Marketing": 70}
    critical_alerts_count: int
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

# ============================================================
# PHASE 28.10 — Business Multi-Agent Coordination Models
# ============================================================

class BusinessCoordinationTraceType(str, Enum):
    ORCHESTRATION = "ORCHESTRATION"
    CONSENSUS = "CONSENSUS"
    CONFLICT_RESOLUTION = "CONFLICT_RESOLUTION"
    REVENUE_OPTIMIZATION = "REVENUE_OPTIMIZATION"
    CLIENT_ADAPTATION = "CLIENT_ADAPTATION"

class BusinessCoordinationTrace(BaseModel):
    id: str
    type: BusinessCoordinationTraceType
    session_id: str
    involved_agents: List[str]
    logic_chain: List[str]
    decisions: List[str]
    confidence_score: float
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class BusinessConflict(BaseModel):
    id: str
    agents: List[str]
    conflict_type: str # BUDGET, TIMELINE, PRIORITY, STRATEGY
    description: str
    severity: str # LOW, MEDIUM, HIGH, CRITICAL
    resolution_proposal: Optional[str] = None
    is_resolved: bool = False

class CrossAgentConsensus(BaseModel):
    subject_id: str
    subject_type: str
    agent_feedback: Dict[str, Dict[str, Any]] # agent_name -> feedback
    consensus_score: float
    final_decision: str
    reasoning: List[str]

class RevenueOptimizationProfile(BaseModel):
    id: str
    current_revenue_state: float
    optimized_revenue_forecast: float
    optimization_strategies: List[str]
    impact_factors: Dict[str, float]
    trace_id: str

class ExecutiveReasoningProfile(BaseModel):
    id: str
    executive_summary: str
    strategic_rationale: List[str]
    risk_assessment: str
    growth_impact_score: float
    involved_business_domains: List[str]

class BusinessEventOrchestrationProfile(BaseModel):
    id: str
    event_type: BusinessEventType
    source_agent: str
    target_agents: List[str]
    orchestration_logic: List[str]
    propagation_status: str # PENDING, SENT, FAILED
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())
