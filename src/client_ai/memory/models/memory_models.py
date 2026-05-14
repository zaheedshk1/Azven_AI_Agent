from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum

class PreferenceSignal(str, Enum):
    POSITIVE = "POSITIVE"
    NEGATIVE = "NEGATIVE"
    NEUTRAL = "NEUTRAL"

class MemoryDomain(str, Enum):
    STYLE = "STYLE"
    MATERIAL = "MATERIAL"
    BUDGET = "BUDGET"
    LIFESTYLE = "LIFESTYLE"
    COLOR = "COLOR"

class PreferenceSnapshot(BaseModel):
    project_id: str
    timestamp: datetime = Field(default_factory=datetime.now)
    domain: MemoryDomain
    key: str
    value: Any
    signal: PreferenceSignal
    confidence: float
    context: Dict[str, Any] = Field(default_factory=dict)

class StyleMemory(BaseModel):
    preferred_styles: Dict[str, float] = Field(default_factory=dict) # style_name -> score
    rejected_styles: List[str] = Field(default_factory=list)
    luxury_inclination: float = 0.5
    minimal_maximal_bias: float = 0.5 # 0 is minimal, 1 is maximal

class MaterialMemory(BaseModel):
    preferred_materials: Dict[str, float] = Field(default_factory=dict)
    rejected_materials: List[str] = Field(default_factory=list)
    finish_preferences: Dict[str, float] = Field(default_factory=dict) # e.g. "matte": 0.8

class BudgetMemory(BaseModel):
    spending_range_preferences: Dict[str, float] = Field(default_factory=dict) # room -> range_score
    luxury_acceptance_score: float = 0.5
    cost_sensitivity: float = 0.5
    optimization_priority: float = 0.5

class LifestyleMemory(BaseModel):
    hosting_frequency: str = "MODERATE"
    work_from_home: bool = False
    family_lifecycle_stage: str = "UNKNOWN"
    wellness_priority: float = 0.5
    pet_friendly: bool = False

class ProjectHistory(BaseModel):
    project_id: str
    project_name: str
    decisions: List[Dict[str, Any]] = Field(default_factory=list)
    accepted_recommendations: List[str] = Field(default_factory=list)
    rejected_recommendations: List[str] = Field(default_factory=list)
    timestamp: datetime

class ClientMemoryProfile(BaseModel):
    client_id: str
    style: StyleMemory = Field(default_factory=StyleMemory)
    material: MaterialMemory = Field(default_factory=MaterialMemory)
    budget: BudgetMemory = Field(default_factory=BudgetMemory)
    lifestyle: LifestyleMemory = Field(default_factory=LifestyleMemory)
    history: List[ProjectHistory] = Field(default_factory=list)
    last_updated: datetime = Field(default_factory=datetime.now)

class PreferenceEvolutionTrace(BaseModel):
    trace_id: str
    client_id: str
    domain: MemoryDomain
    change_type: str # REINFORCEMENT, CONFLICT, EVOLUTION
    source_project: str
    logic: List[str]
    confidence_score: float
    timestamp: datetime = Field(default_factory=datetime.now)
    metadata: Dict[str, Any] = Field(default_factory=dict)
