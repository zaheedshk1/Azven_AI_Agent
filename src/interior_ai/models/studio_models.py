from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime
from ..models.boq_models import BudgetTier
from ..ontology.style_types import InteriorStyle

class InteriorRiskScore(BaseModel):
    category: str # circulation, style, budget, etc.
    score: float # 0.0 to 1.0
    status: str # HEALTHY, WARNING, CRITICAL
    findings: List[str] = Field(default_factory=list)

class InteriorDesignInsight(BaseModel):
    insight_id: str
    category: str
    message: str
    impact: Dict[str, str]
    timestamp: datetime = Field(default_factory=datetime.now)

class InteriorStudioSession(BaseModel):
    session_id: str
    project_id: str
    target_style: Optional[InteriorStyle] = None
    target_budget: Optional[BudgetTier] = None
    status: str = "ACTIVE"
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)

class InteriorStudioTrace(BaseModel):
    trace_id: str = Field(default_factory=lambda: str(datetime.now().timestamp()))
    session_id: str
    operation: str
    input_data: Dict[str, Any]
    output_data: Dict[str, Any]
    duration_ms: float
    timestamp: datetime = Field(default_factory=datetime.now)
