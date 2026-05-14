from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum

class AgeGroup(str, Enum):
    TODDLER = "TODDLER"
    KID = "KID"
    TEENAGER = "TEENAGER"
    ADULT = "ADULT"
    ELDERLY = "ELDERLY"

class RelationshipType(str, Enum):
    SPOUSE = "SPOUSE"
    CHILD = "CHILD"
    PARENT = "PARENT"
    SIBLING = "SIBLING"
    RELATIVE = "RELATIVE"
    OTHER = "OTHER"

class FamilyMember(BaseModel):
    id: str
    age_group: AgeGroup
    relationship: RelationshipType
    occupation: Optional[str] = None
    mobility_constraints: bool = False
    privacy_priority: float = 0.5 # 0 to 1

class FamilyStructure(BaseModel):
    members: List[FamilyMember]
    total_count: int
    has_elderly: bool = False
    has_kids: bool = False
    is_multi_generational: bool = False

class ClientCategory(str, Enum):
    SINGLE = "SINGLE"
    COUPLE = "COUPLE"
    NUCLEAR_FAMILY = "NUCLEAR_FAMILY"
    JOINT_FAMILY = "JOINT_FAMILY"
    LUXURY_CLIENT = "LUXURY_CLIENT"
    BUDGET_CONSCIOUS = "BUDGET_CONSCIOUS"
    WORK_FROM_HOME = "WORK_FROM_HOME"
    ELDERLY_FOCUSED = "ELDERLY_FOCUSED"
    KIDS_FOCUSED = "KIDS_FOCUSED"
    PET_FRIENDLY = "PET_FRIENDLY"

class LifestyleType(str, Enum):
    LUXURY = "LUXURY"
    MINIMALIST = "MINIMALIST"
    SOCIAL = "SOCIAL"
    PRIVATE = "PRIVATE"
    PRODUCTIVITY = "PRODUCTIVITY"
    ENTERTAINMENT = "ENTERTAINMENT"
    WELLNESS = "WELLNESS"

class PrivacyLevel(str, Enum):
    HIGH = "HIGH"
    MODERATE = "MODERATE"
    SOCIAL = "SOCIAL"

class ClientProfile(BaseModel):
    client_id: str
    category: ClientCategory
    family: FamilyStructure
    lifestyle: List[LifestyleType]
    privacy_preference: PrivacyLevel
    occupation: List[str] = Field(default_factory=list)
    metadata: Dict[str, Any] = Field(default_factory=dict)

class SemanticTrace(BaseModel):
    id: str
    source_input: Dict[str, Any]
    classification_logic: List[str]
    inferred_requirements: List[str]
    confidence: float
    timestamp: str
