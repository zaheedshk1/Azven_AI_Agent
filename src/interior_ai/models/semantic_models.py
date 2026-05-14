from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime
from ..ontology.room_types import RoomType

class SemanticReasoningStep(BaseModel):
    description: str
    evidence: List[str]
    confidence_impact: float

class SemanticTrace(BaseModel):
    trace_id: str = Field(default_factory=lambda: str(datetime.now().timestamp()))
    room_id: str
    classification: RoomType
    confidence: float
    reasoning_steps: List[SemanticReasoningStep]
    timestamp: datetime = Field(default_factory=datetime.now)

class RoomClassificationResult(BaseModel):
    room_id: str
    predicted_type: RoomType
    confidence: float
    alternatives: Dict[RoomType, float]
    trace: SemanticTrace

class InteriorSemanticAnalysis(BaseModel):
    session_id: str
    classifications: List[RoomClassificationResult]
    adjacency_verdicts: List[Dict[str, Any]]
    overall_usability_score: float
    timestamp: datetime = Field(default_factory=datetime.now)
