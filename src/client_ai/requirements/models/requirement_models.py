from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum

class RequirementPriority(str, Enum):
    MANDATORY = "MANDATORY"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    OPTIONAL = "OPTIONAL"

class RequirementCategory(str, Enum):
    SPATIAL = "SPATIAL"
    FUNCTIONAL = "FUNCTIONAL"
    EMOTIONAL = "EMOTIONAL"
    ZONING = "ZONING"
    MATERIAL = "MATERIAL"
    BUDGETARY = "BUDGETARY"

class ArchitecturalRequirement(BaseModel):
    id: str
    category: RequirementCategory
    subtype: str
    description: str
    priority: RequirementPriority
    impact: Dict[str, Any] = Field(default_factory=dict) # spatial, privacy, lighting, etc.
    source_signals: List[str] = Field(default_factory=list) # questionnaire answers, statements

class DesignIntent(BaseModel):
    id: str
    primary_intent: str # e.g., "LUXURY", "WELLNESS"
    secondary_intents: List[str] = Field(default_factory=list)
    confidence: float
    reasoning: List[str] = Field(default_factory=list)

class ConstraintWarning(BaseModel):
    id: str
    type: str
    message: str
    severity: str # "CRITICAL", "WARNING", "INFO"
    conflicting_requirements: List[str]
    suggested_compromise: Optional[str] = None

class RequirementTrace(BaseModel):
    id: str
    requirement_id: str
    inference_chain: List[str]
    intent_mapping: str
    timestamp: str
