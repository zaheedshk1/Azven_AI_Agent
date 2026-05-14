from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime
from ..furniture.furniture_dimensions import FurnitureDimension

class FurnitureItem(BaseModel):
    item_id: str
    type: str # e.g., KING_BED
    category: str # e.g., BEDROOM
    position: List[float] # [x, y, rotation]
    dimensions: FurnitureDimension
    metadata: Dict[str, Any] = Field(default_factory=dict)

class FurnitureClearanceViolation(BaseModel):
    item_id: str
    violation_type: str # COLLISION, CLEARANCE_VOILATION, CIRCULATION_BLOCK
    severity: str # LOW, MEDIUM, HIGH, CRITICAL
    message: str
    affected_area: Dict[str, Any] # geometry of the violation

class FurnitureValidationReport(BaseModel):
    session_id: str
    violations: List[FurnitureClearanceViolation]
    usability_score: float # 0 to 100
    timestamp: datetime = Field(default_factory=datetime.now)

class FurnitureLayoutSuggestion(BaseModel):
    suggestion_id: str
    item_id: str
    original_position: List[float]
    suggested_position: List[float]
    reasoning: List[str]
    improvement_score: float

class FurnitureTrace(BaseModel):
    trace_id: str = Field(default_factory=lambda: str(datetime.now().timestamp()))
    operation: str
    logic_steps: List[str]
    decisions: List[Dict[str, Any]]
    timestamp: datetime = Field(default_factory=datetime.now)
