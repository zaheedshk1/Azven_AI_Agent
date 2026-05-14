from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime

class CoordinationTraceType(str, Enum):
    PROPAGATION = "PROPAGATION"
    SYNCHRONIZATION = "SYNCHRONIZATION"
    OPTIMIZATION = "OPTIMIZATION"
    CONFLICT = "CONFLICT"
    INTENT_EVOLUTION = "INTENT_EVOLUTION"

class CoordinationTrace(BaseModel):
    id: str
    type: CoordinationTraceType
    session_id: str
    description: str
    involved_agents: List[str]
    impacted_components: List[str]
    logic_chain: List[str]
    metadata: Dict[str, Any] = Field(default_factory=dict)
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class SharedClientReasoning(BaseModel):
    client_id: str
    lifestyle_summary: str
    emotional_intent_summary: str
    privacy_requirements: List[str]
    circulation_expectations: List[str]
    accessibility_requirements: List[str]
    budget_constraints: Dict[str, Any]
    luxury_expectations: float # 0 to 1
    wellness_goals: List[str]
    material_preferences: List[str]
    priority_map: Dict[str, float]

class DesignIntentType(str, Enum):
    SPATIAL = "SPATIAL"
    EMOTIONAL = "EMOTIONAL"
    FINANCIAL = "FINANCIAL"
    AESTHETIC = "AESTHETIC"
    FUNCTIONAL = "FUNCTIONAL"
    FAMILY = "FAMILY"
    WELLNESS = "WELLNESS"

class IntentModel(BaseModel):
    type: DesignIntentType
    goals: List[str]
    constraints: List[str]
    priority: float # 0 to 1
    confidence: float # 0 to 1
    reasoning: List[str]

class UnifiedDesignIntent(BaseModel):
    client_id: str
    intents: Dict[DesignIntentType, IntentModel]
    global_score: float
    conflicts: List[str]
    timestamp: str = Field(default_factory=lambda: datetime.now().isoformat())

class AgentConflict(BaseModel):
    id: str
    agents: List[str]
    conflict_type: str
    description: str
    severity: str # LOW, MEDIUM, HIGH, CRITICAL
    resolution_strategy: str
    is_resolved: bool = False
    trace_id: Optional[str] = None

class OptimizationGoal(BaseModel):
    dimension: str # comfort, luxury, wellness, etc.
    target_score: float
    current_score: float
    improvement_strategy: str
