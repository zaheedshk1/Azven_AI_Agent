from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum

class RecommendationCategory(str, Enum):
    LIFESTYLE = "LIFESTYLE"
    SPACE_OPTIMIZATION = "SPACE_OPTIMIZATION"
    BUDGET_AWARE = "BUDGET_AWARE"
    EMOTIONAL_IMPROVEMENT = "EMOTIONAL_IMPROVEMENT"
    FURNITURE = "FURNITURE"
    MATERIAL = "MATERIAL"

class RecommendationPriority(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"

class RecommendationTrace(BaseModel):
    logic_chain: List[str]
    signals: List[str]
    confidence_score: float
    timestamp: str

class ClientRecommendation(BaseModel):
    id: str
    title: str
    description: str
    category: RecommendationCategory
    priority: RecommendationPriority
    impact_score: float # 0 to 1
    feasibility_score: float # 0 to 1
    reasoning: str
    trace: Optional[RecommendationTrace] = None
    metadata: Dict[str, Any] = Field(default_factory=dict)

class RecommendationConflict(BaseModel):
    recommendation_ids: List[str]
    description: str
    severity: str # LOW, MEDIUM, HIGH
    resolution_strategy: str

class ClientInsight(BaseModel):
    category: str
    insight: str
    supporting_data: List[str]

class ClientRecommendationScore(BaseModel):
    overall_usability: float
    emotional_harmony: float
    budget_alignment: float
    spatial_efficiency: float

class RecommendationBundle(BaseModel):
    client_id: str
    recommendations: List[ClientRecommendation]
    conflicts: List[RecommendationConflict]
    insights: List[ClientInsight]
    scores: ClientRecommendationScore
    summary: str
