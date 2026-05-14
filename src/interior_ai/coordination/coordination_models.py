from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum

class AgentPriority(str, Enum):
    CRITICAL = "CRITICAL"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"

class AgentCapability(str, Enum):
    GEOMETRY = "geometry"
    COMPLIANCE = "compliance"
    INTERIOR = "interior"
    BOQ = "boq"
    RECOMMENDATION = "recommendation"
    SPATIAL = "spatial"
    DESIGN_STUDIO = "design_studio"

class ReasoningTrace(BaseModel):
    agent_id: str
    step: str
    logic: str
    confidence: float
    metadata: Dict[str, Any] = Field(default_factory=dict)

class AgentRecommendation(BaseModel):
    agent_id: str
    category: str
    suggestion: str
    impact: Dict[str, float]
    priority: AgentPriority
    reasoning: List[str]

class CoordinationConflict(BaseModel):
    conflict_id: str
    agents_involved: List[str]
    description: str
    severity: AgentPriority
    resolution_strategy: str
    suggested_alternative: Optional[str] = None

class DesignConsensus(BaseModel):
    consensus_decision: str
    contributing_agents: List[str]
    benefits: Dict[str, str]
    overall_score: float

class AgentMetadata(BaseModel):
    agent_id: str
    capabilities: List[AgentCapability]
    priority: AgentPriority
    reasoning_channels: List[str]
    recommendation_categories: List[str]
    conflict_types: List[str]
    scoring_influence: float

class SharedReasoning(BaseModel):
    geometry_reasoning: List[ReasoningTrace] = Field(default_factory=list)
    compliance_reasoning: List[ReasoningTrace] = Field(default_factory=list)
    interior_reasoning: List[ReasoningTrace] = Field(default_factory=list)
    boq_reasoning: List[ReasoningTrace] = Field(default_factory=list)
    spatial_reasoning: List[ReasoningTrace] = Field(default_factory=list)
    final_reasoning: List[ReasoningTrace] = Field(default_factory=list)
