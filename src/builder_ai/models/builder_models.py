from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime

class TradeType(str, Enum):
    CIVIL = "CIVIL"
    ELECTRICAL = "ELECTRICAL"
    PLUMBING = "PLUMBING"
    CARPENTRY = "CARPENTRY"
    PAINTING = "PAINTING"
    FLOORING = "FLOORING"
    CEILING = "CEILING"
    HVAC = "HVAC"
    FABRICATION = "FABRICATION"
    STYLING = "STYLING"

class LaborCategory(str, Enum):
    SKILLED = "SKILLED"
    SEMI_SKILLED = "SEMI_SKILLED"
    HELPER = "HELPER"
    SUPERVISOR = "SUPERVISOR"
    SPECIALIST = "SPECIALIST"

class ExecutionPhase(str, Enum):
    SITE_PREP = "SITE_PREP"
    STRUCTURAL = "STRUCTURAL"
    MEP_ROUGH_IN = "MEP_ROUGH_IN"
    SURFACE_FINISH = "SURFACE_FINISH"
    INSTALLATION = "INSTALLATION"
    FINISHING_TOUCHES = "FINISHING_TOUCHES"
    HANDOVER = "HANDOVER"

class MilestoneStatus(str, Enum):
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    DELAYED = "DELAYED"
    BLOCKED = "BLOCKED"

class RiskLevel(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

class ContractorProfile(BaseModel):
    id: str
    name: str
    specialization: List[TradeType]
    experience_years: int
    workforce_scale: int
    reliability_score: float
    location: str

class SiteActivity(BaseModel):
    id: str
    name: str
    trade: TradeType
    phase: ExecutionPhase
    duration_days: int
    labor_required: Dict[LaborCategory, int]
    prerequisites: List[str] = Field(default_factory=list)
    status: MilestoneStatus = MilestoneStatus.PENDING
    start_date: Optional[str] = None
    end_date: Optional[str] = None

class ExecutionDependency(BaseModel):
    task_id: str
    dependent_on_id: str
    dependency_type: str # FS (Finish-to-Start), SS (Start-to-Start)
    lag_days: int = 0

class Milestone(BaseModel):
    id: str
    name: str
    description: str
    target_date: str
    status: MilestoneStatus = MilestoneStatus.PENDING
    required_tasks: List[str] # List of SiteActivity IDs
    blocking_tasks: List[str] = Field(default_factory=list)

class ExecutionRisk(BaseModel):
    id: str
    source_task_id: str
    risk_type: str # e.g., "DELAY", "REWORK", "SAFETY"
    probability: float
    impact_days: int
    level: RiskLevel
    mitigation_strategy: str

class DelayPropagation(BaseModel):
    source_delay_days: int
    impacted_tasks: List[str] # List of SiteActivity IDs
    total_schedule_impact: int
    critical_path_affected: bool

class WorkflowGraph(BaseModel):
    nodes: List[Dict[str, Any]] # Tasks
    edges: List[Dict[str, Any]] # Dependencies
    critical_path: List[str] # List of task IDs

class LaborCrew(BaseModel):
    id: str
    name: str
    trade: TradeType
    supervisor_id: str
    members_count: int
    skill_distribution: Dict[LaborCategory, int]
    current_task_id: Optional[str] = None
    efficiency_rating: float = 1.0

class ShiftType(str, Enum):
    MORNING = "MORNING"
    AFTERNOON = "AFTERNOON"
    EVENING = "EVENING"
    NIGHT = "NIGHT"

class ShiftSchedule(BaseModel):
    id: str
    type: ShiftType
    start_time: str # ISO time
    end_time: str # ISO time
    crew_ids: List[str]
    is_active: bool = True

class LaborAssignment(BaseModel):
    id: str
    task_id: str
    crew_id: str
    shift_id: str
    assignment_date: str
    estimated_duration_hours: int

class SiteZoneCongestion(BaseModel):
    zone_id: str
    current_crew_count: int
    max_safe_capacity: int
    congestion_level: float # 0.0 to 1.0
    active_trades: List[TradeType]

class ProductivityForecast(BaseModel):
    task_id: str
    expected_completion_rate: float # e.g., units per hour
    current_efficiency: float
    delay_probability: float
    resource_bottleneck: bool

class WorkforceTrace(BaseModel):
    id: str
    action: str
    crew_id: Optional[str] = None
    logic_chain: List[str]
    impact_level: RiskLevel
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class DeliveryStatus(str, Enum):
    SCHEDULED = "SCHEDULED"
    IN_TRANSIT = "IN_TRANSIT"
    ARRIVED = "ARRIVED"
    UNLOADING = "UNLOADING"
    STAGED = "STAGED"
    DELAYED = "DELAYED"

class SiteDelivery(BaseModel):
    id: str
    material_name: str
    quantity: float
    unit: str
    estimated_arrival: str # ISO
    actual_arrival: Optional[str] = None
    status: DeliveryStatus = DeliveryStatus.SCHEDULED
    vendor_id: str
    staging_zone_id: Optional[str] = None
    unloading_slot_id: Optional[str] = None

class UnloadingSlot(BaseModel):
    id: str
    start_time: str
    end_time: str
    capacity_level: float # 0.0 to 1.0
    assigned_delivery_ids: List[str] = Field(default_factory=list)

class StagingZone(BaseModel):
    id: str
    name: str
    max_capacity: float
    current_load: float
    supported_materials: List[str]
    is_hazardous_safe: bool = False
    is_climate_controlled: bool = False

class SiteInventory(BaseModel):
    material_id: str
    on_site_quantity: float
    staged_quantity: float
    installed_quantity: float
    location_id: str
    last_updated: str = Field(default_factory=lambda: datetime.now().isoformat())

class MaterialConsumption(BaseModel):
    material_id: str
    daily_usage_forecast: float
    days_inventory_remaining: int
    shortage_risk: bool
    reorder_trigger_level: float

class LogisticsRisk(BaseModel):
    id: str
    risk_type: str # e.g., "DELIVERY_DELAY", "STORAGE_OVERFLOW"
    impact_tasks: List[str]
    probability: float
    severity: RiskLevel

class SiteLogisticsTrace(BaseModel):
    id: str
    action: str
    material_id: Optional[str] = None
    logic_chain: List[str]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class InstallationStatus(str, Enum):
    NOT_STARTED = "NOT_STARTED"
    SURFACE_PREP = "SURFACE_PREP"
    IN_PROGRESS = "IN_PROGRESS"
    VALIDATING = "VALIDATING"
    COMPLETED = "COMPLETED"
    REWORK_REQUIRED = "REWORK_REQUIRED"

class SurfaceCondition(BaseModel):
    moisture_level: float
    flatness_mm: float
    is_dust_free: bool
    is_cured: bool
    substrate_type: str

class QualityCheckpoint(BaseModel):
    id: str
    name: str
    requirement: str
    is_approved: bool = False
    inspector_id: Optional[str] = None
    timestamp: Optional[str] = None

class FinishProtection(BaseModel):
    id: str
    target_finish: str # e.g., "MARBLE_FLOOR"
    protection_type: str # e.g., "PLYWOOD_COVER"
    is_applied: bool = False
    removal_date: Optional[str] = None

class InstallationEnvironment(BaseModel):
    temperature_c: float
    humidity_percent: float
    dust_level: str # LOW, MEDIUM, HIGH
    ventilation_status: str

class InstallationStep(BaseModel):
    id: str
    description: str
    order: int
    is_completed: bool = False
    required_tools: List[str]

class InstallationRisk(BaseModel):
    id: str
    type: str # e.g., "MOISTURE_CONFLICT", "SEQUENCE_VIOLATION"
    severity: RiskLevel
    description: str
    mitigation: str

class InstallationTrace(BaseModel):
    id: str
    action: str
    task_id: str
    logic_chain: List[str]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class ExecutionProgress(BaseModel):
    task_id: str
    percentage_complete: float
    status: MilestoneStatus
    last_updated: str = Field(default_factory=lambda: datetime.now().isoformat())

class DelayEvent(BaseModel):
    id: str
    source_task_id: str
    delay_days: int
    reason: str
    impact_level: RiskLevel

class ExecutionBottleneck(BaseModel):
    id: str
    description: str
    impacted_tasks: List[str]
    severity: RiskLevel
    root_cause: str

class RecoveryAction(BaseModel):
    action_type: str # e.g., "ADD_MANPOWER", "PARALLEL_EXECUTION"
    description: str
    estimated_days_saved: int

class RecoveryPlan(BaseModel):
    id: str
    target_milestone_id: str
    actions: List[RecoveryAction]
    confidence_level: float

class HealthCategory(str, Enum):
    SCHEDULE = "SCHEDULE"
    QUALITY = "QUALITY"
    WORKFORCE = "WORKFORCE"
    LOGISTICS = "LOGISTICS"
    FINANCIAL = "FINANCIAL"

class ExecutionHealthScore(BaseModel):
    overall_score: float # 0 to 100
    category_scores: Dict[HealthCategory, float]
    status_label: str # e.g., "HEALTHY", "WARNING", "CRITICAL"

class ContractorPerformanceMetrics(BaseModel):
    contractor_id: str
    speed_rating: float # 0 to 1.0
    reliability_rating: float
    quality_rating: float
    delay_frequency: float

class ExecutionDrift(BaseModel):
    metric: str
    planned_value: float
    actual_value: float
    variance: float
    is_critical: bool

class ProgressTrace(BaseModel):
    id: str
    action: str
    details: List[str]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class ExecutionConflictType(str, Enum):
    TRADE_OVERLAP = "TRADE_OVERLAP"
    ZONE_CONGESTION = "ZONE_CONGESTION"
    SEQUENCE_VIOLATION = "SEQUENCE_VIOLATION"
    RESOURCE_CONTENTION = "RESOURCE_CONTENTION"
    LOGISTICS_DEADLOCK = "LOGISTICS_DEADLOCK"

class ExecutionConflict(BaseModel):
    id: str
    type: ExecutionConflictType
    description: str
    involved_task_ids: List[str]
    severity: RiskLevel
    resolution_strategy: str

class OptimizationTarget(str, Enum):
    DURATION = "DURATION"
    COST = "COST"
    SAFETY = "SAFETY"
    QUALITY = "QUALITY"
    RESOURCE_UTILIZATION = "RESOURCE_UTILIZATION"

class OptimizationPlan(BaseModel):
    id: str
    target: OptimizationTarget
    original_estimated_days: int
    optimized_estimated_days: int
    actions: List[str]
    confidence_score: float

class LaborRecommendation(BaseModel):
    task_id: str
    current_crew_id: Optional[str]
    recommended_action: str # e.g., "ADD_SKILLED_LABOR", "REASSIGN_TO_ZONE_B"
    impact_description: str
    priority: RiskLevel

class ResourceBalance(BaseModel):
    category: str # e.g., "SKILLED_LABOR", "EXCAVATOR", "MARBLE_STOCK"
    available: float
    required: float
    is_balanced: bool
    surplus_deficit: float

class AdvisoryTrace(BaseModel):
    id: str
    recommendation_type: str
    subject_id: str
    logic_chain: List[str]
    data_sources: List[str] # e.g., "LABOR_ENGINE", "LOGISTICS_ENGINE"
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class SiteEventType(str, Enum):
    DELIVERY_ARRIVAL = "DELIVERY_ARRIVAL"
    INSPECTION_COMPLETED = "INSPECTION_COMPLETED"
    LABOR_CHECK_IN = "LABOR__CHECK_IN"
    LABOR_CHECK_OUT = "LABOR_CHECK_OUT"
    TASK_PROGRESS_UPDATE = "TASK_PROGRESS_UPDATE"
    DELAY_FLAGGED = "DELAY_FLAGGED"
    RECOVERY_ACTIVATED = "RECOVERY_ACTIVATED"
    SAFETY_INCIDENT = "SAFETY__INCIDENT"

class SiteEvent(BaseModel):
    id: str
    type: SiteEventType
    source_id: str # e.g., Task ID, Crew ID, Delivery ID
    details: Dict[str, Any]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class RealTimeAlert(BaseModel):
    id: str
    severity: RiskLevel
    message: str
    affected_trades: List[TradeType]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class LiveSiteStatus(BaseModel):
    active_crew_count: int
    active_task_ids: List[str]
    current_congestion_level: float
    overall_health: str
    last_event_id: Optional[str]

class RealTimeTrace(BaseModel):
    id: str
    event_id: str
    action_triggered: str
    logic_chain: List[str]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class ConstructionTrace(BaseModel):
    id: str
    action: str
    subject_id: str
    logic_chain: List[str]
    involved_trades: List[TradeType]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class AgentType(str, Enum):
    CLIENT = "CLIENT"
    INTERIOR = "INTERIOR"
    ARCHITECTURAL = "ARCHITECTURAL"
    VENDOR = "VENDOR"
    PROCUREMENT = "PROCUREMENT"
    BOQ = "BOQ"
    COMPLIANCE = "COMPLIANCE"
    SPATIAL = "SPATIAL"
    RECOMMENDATION = "RECOMMENDATION"
    BUILDER = "BUILDER"

class CoordinationMessage(BaseModel):
    id: str
    sender: AgentType
    receiver: AgentType
    content: Dict[str, Any]
    priority: int = 1
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class ExecutionConsensus(BaseModel):
    id: str
    subject_id: str
    proposed_change: Dict[str, Any]
    votes: Dict[AgentType, bool]
    status: str # PENDING, APPROVED, REJECTED
    final_decision: Optional[Dict[str, Any]] = None

class MultiAgentTrace(BaseModel):
    id: str
    action: str
    involved_agents: List[AgentType]
    logic_chain: List[str]
    impact_level: RiskLevel
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())
