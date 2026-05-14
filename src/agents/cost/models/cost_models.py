from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class BOQItem(BaseModel):
    item_id: str
    description: str
    quantity: float
    unit: str # e.g., sqm, rm, nos
    rate: float
    total: float
    category: str # e.g., "Flooring", "Painting"

class QuantityResult(BaseModel):
    category: str
    value: float
    unit: str
    details: Dict[str, float] = Field(default_factory=dict)

class MaterialAnalysis(BaseModel):
    material_id: str
    category: str
    classification: str # LUXURY, STANDARD, BASIC
    compatibility: List[str]
    durability_score: float
    risks: List[str]

class BudgetAnalysis(BaseModel):
    total_estimated_cost: float
    budget_limit: float
    overrun: float
    status: str # WITHIN_BUDGET, OVER_BUDGET
    cost_heavy_zones: List[str]

class CostOptimization(BaseModel):
    original_item: str
    suggested_alternative: str
    potential_saving: float
    impact: str

class EstimationSummary(BaseModel):
    total_cost: float
    cost_per_sqft: float
    package_breakdown: Dict[str, float]

class CostResult(BaseModel):
    status: str
    score: float
    boq: List[BOQItem]
    summary: EstimationSummary
    analysis: BudgetAnalysis
    optimizations: List[CostOptimization]
    reasoning: List[str]
    metadata: Dict[str, Any] = Field(default_factory=dict)
