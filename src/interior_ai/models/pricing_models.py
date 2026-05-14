from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from .boq_models import BudgetTier, ExecutionType

class MaterialPrice(BaseModel):
    material_id: str
    name: str
    unit: str
    base_price: float # Per unit
    budget_tier: BudgetTier
    vendor_id: Optional[str] = None

class LaborRate(BaseModel):
    execution_type: ExecutionType
    unit: str
    rate_per_unit: float
    complexity_multiplier: float = 1.0

class PricingCatalog(BaseModel):
    materials: List[MaterialPrice]
    labor_rates: List[LaborRate]
    markup_percentage: float = 0.1 # Default 10%
    contingency_percentage: float = 0.05 # Default 5%
