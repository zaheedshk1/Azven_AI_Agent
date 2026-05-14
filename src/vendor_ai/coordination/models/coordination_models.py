from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime

class VendorCoordinationTraceType(str, Enum):
    SYNCHRONIZATION = "SYNCHRONIZATION"
    OPTIMIZATION = "OPTIMIZATION"
    CONFLICT = "CONFLICT"
    CONSENSUS = "CONSENSUS"
    NEGOTIATION = "NEGOTIATION"
    ORCHESTRATION = "ORCHESTRATION"
    COLLABORATION = "COLLABORATION"
    ESCALATION = "ESCALATION"
    SCHEDULING = "SCHEDULING"
    REALTIME = "REALTIME"
    EXECUTION = "EXECUTION"
    BUDGET_PROPAGATION = "BUDGET_PROPAGATION"

class ExecutionMilestone(BaseModel):
    id: str
    name: str
    involved_agents: List[str]
    status: str # PENDING, SYNCED, COMPLETED
    sync_details: Dict[str, Any] = Field(default_factory=dict)

class GlobalBudgetState(BaseModel):
    session_id: str
    total_budget: float
    allocated_design: float
    allocated_procurement: float
    allocated_execution: float
    remaining_buffer: float
    propagation_trace_id: Optional[str] = None

class VendorAwareDesignConstraint(BaseModel):
    id: str
    agent_source: str # e.g., "VENDOR_AI"
    target_agents: List[str] # e.g., ["ARCHITECTURAL", "INTERIOR"]
    constraint_type: str # e.g., "AVAILABILITY", "DIMENSION"
    description: str
    impact_severity: str

class ProcurementEventType(str, Enum):
    INVENTORY_CHANGE = "INVENTORY_CHANGE"
    PRICE_CHANGE = "PRICE_CHANGE"
    DELIVERY_UPDATE = "DELIVERY_UPDATE"
    V_EVENT = "VENDOR_EVENT"
    ALERT = "ALERT"
    RECOMMENDATION_ADAPTED = "RECOMMENDATION_ADAPTED"

class ProcurementEvent(BaseModel):
    id: str
    session_id: str
    event_type: ProcurementEventType
    payload: Dict[str, Any]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class InventoryState(BaseModel):
    item_id: str
    stock_level: int
    status: str # AVAILABLE, LOW_STOCK, OUT_OF_STOCK
    reserved_quantity: int = 0
    backorder_available: bool = False

class PricingUpdate(BaseModel):
    item_id: str
    old_price: float
    new_price: float
    fluctuation_percentage: float
    reason: str

class RealTimeAlert(BaseModel):
    id: str
    severity: str # LOW, MEDIUM, HIGH, CRITICAL
    alert_type: str
    message: str
    impacted_items: List[str]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class RealTimeTrace(BaseModel):
    id: str
    session_id: str
    action: str
    logic_chain: List[str]
    event_id: Optional[str] = None
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class CollaborationTrace(BaseModel):
    id: str
    session_id: str
    involved_partners: List[str] # e.g., ["Vendor", "Transport", "Installer"]
    action: str
    logic_chain: List[str]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class DeliverySlot(BaseModel):
    item_id: str
    vendor_id: str
    transport_partner: str
    scheduled_time: str
    unloading_window_minutes: int
    site_access_granted: bool = False

class InstallationTask(BaseModel):
    item_id: str
    contractor_id: str
    prerequisites: List[str] # e.g., ["FLOORING_DONE", "CEILING_DONE"]
    scheduled_start: str
    estimated_duration_hours: int
    status: str = "PENDING"

class ProcurementEscalation(BaseModel):
    id: str
    severity: str # MEDIUM, HIGH, CRITICAL
    reason: str
    impacted_milestones: List[str]
    assigned_to: str
    status: str = "OPEN"
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class SiteReadinessReport(BaseModel):
    site_id: str
    is_ready: bool
    category_readiness: Dict[str, bool]
    blockers: List[str]
    last_verified: str = Field(default_factory=lambda: datetime.now().isoformat())

class VendorCoordinationTrace(BaseModel):
    id: str
    type: VendorCoordinationTraceType
    session_id: str
    description: str
    involved_agents: List[str]
    logic_chain: List[str]
    metadata: Dict[str, Any] = Field(default_factory=dict)
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class ProcurementConsensus(BaseModel):
    item_id: str
    agent_scores: Dict[str, float] # Agent Name -> Score (0-1)
    consensus_score: float
    recommendation: str
    is_approved: bool
    conflicts: List[str] = Field(default_factory=list)

class VendorAgentConflict(BaseModel):
    id: str
    agents: List[str]
    conflict_type: str # BUDGET, COMPLIANCE, AESTHETIC, LEAD_TIME
    description: str
    severity: str # LOW, MEDIUM, HIGH, CRITICAL
    resolution_proposal: str
    is_resolved: bool = False

class CrossAgentMaterialState(BaseModel):
    material_id: str
    architectural_approval: bool = False
    interior_approval: bool = False
    compliance_approval: bool = False
    procurement_readiness: bool = False
    current_status: str = "PENDING" # PENDING, APPROVED, REJECTED, SUBSTITUTED
