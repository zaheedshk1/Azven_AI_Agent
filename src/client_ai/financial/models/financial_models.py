from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field
from enum import Enum

class BudgetTier(str, Enum):
    ECONOMY = "ECONOMY"
    MID_RANGE = "MID_RANGE"
    PREMIUM = "PREMIUM"
    LUXURY = "LUXURY"
    ULTRA_LUXURY = "ULTRA_LUXURY"

class FinancialTrace(BaseModel):
    logic: List[str]
    impact: Dict[str, Any]
    confidence: float
    timestamp: str

class BudgetExpectation(BaseModel):
    client_budget: float
    estimated_cost_range: tuple[float, float]
    realism_score: float # 0 to 1
    mismatch_detected: bool
    warnings: List[str]

class ClientBudgetProfile(BaseModel):
    client_id: str
    tier: BudgetTier
    spending_comfort: float # 0 to 1
    luxury_tendency: float # 0 to 1
    affordability_limit: float
    tier_logic: List[str]

class CostConflict(BaseModel):
    severity: str # LOW, MEDIUM, HIGH, CRITICAL
    category: str
    description: str
    impact_amount: float
    recovery_plan: List[str]

class ROIScore(BaseModel):
    item_name: str
    score: float # 0 to 1
    value_gain: str
    maintenance_impact: str
    long_term_value: str

class UpgradeSuggestion(BaseModel):
    original_item: str
    suggested_upgrade: str
    cost_delta: float
    roi_impact: float
    visual_impact: str
    reasoning: str

class DowngradeSuggestion(BaseModel):
    original_item: str
    suggested_alternative: str
    cost_saving: float
    quality_impact: str
    functional_preservation: bool
    reasoning: str

class BudgetPhase(BaseModel):
    phase_number: int
    title: str
    description: str
    items: List[str]
    estimated_cost: float
    priority: str # CRITICAL, DEFERRABLE, OPTIONAL

class BudgetPhasePlan(BaseModel):
    phases: List[BudgetPhase]
    total_estimated: float
    phasing_strategy: str

class FinancialReasoningResponse(BaseModel):
    profile: ClientBudgetProfile
    expectations: BudgetExpectation
    conflicts: List[CostConflict]
    roi_analysis: List[ROIScore]
    upgrades: List[UpgradeSuggestion]
    downgrades: List[DowngradeSuggestion]
    phasing: BudgetPhasePlan
    trace: FinancialTrace
