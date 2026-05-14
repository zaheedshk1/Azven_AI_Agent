from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from enum import Enum
from datetime import datetime
from .boq_models import BudgetTier

class RecommendationPriority(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"

class RecommendationCategory(str, Enum):
    LUXURY = "LUXURY"
    CIRCULATION = "CIRCULATION"
    MOOD = "MOOD"
    LIGHTING = "LIGHTING"
    MATERIAL = "MATERIAL"
    BUDGET = "BUDGET"
    STYLE = "STYLE"
    SPACE = "SPACE"

class InteriorRecommendation(BaseModel):
    recommendation_id: str
    category: RecommendationCategory
    title: str
    description: str
    priority: RecommendationPriority
    impact_scores: Dict[str, float] # e.g., {"luxury": 0.8, "circulation": 0.4}
    reasoning_trace: List[str]
    suggested_alternatives: List[str] = Field(default_factory=list)
    metadata: Dict[str, Any] = Field(default_factory=dict)

class InteriorDesignScore(BaseModel):
    luxury_score: float = 0.0
    comfort_score: float = 0.0
    openness_score: float = 0.0
    ambience_score: float = 0.0
    circulation_score: float = 0.0
    harmony_score: float = 0.0
    overall_score: float = 0.0

class RecommendationReport(BaseModel):
    room_id: str
    current_scores: InteriorDesignScore
    recommendations: List[InteriorRecommendation]
    potential_scores: InteriorDesignScore
    timestamp: datetime = Field(default_factory=datetime.now)

class RecommendationTrace(BaseModel):
    trace_id: str = Field(default_factory=lambda: str(datetime.now().timestamp()))
    advisor: str
    logic_steps: List[str]
    timestamp: datetime = Field(default_factory=datetime.now)
