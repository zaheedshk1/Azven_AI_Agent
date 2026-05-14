from pydantic import BaseModel
from typing import List, Dict, Any, Optional

class QuantityMeasurement(BaseModel):
    item_id: str
    raw_value: float
    wastage_factor: float = 1.0
    calculated_quantity: float
    unit: str
    formula_used: str

class MaterialTakeoffReport(BaseModel):
    room_id: str
    measurements: List[QuantityMeasurement]
    total_area_sqft: float
    perimeter_rft: float

class CostOptimizationSuggestion(BaseModel):
    original_item: str
    suggested_alternative: str
    cost_saving: float
    impact_on_quality: str # LOW, MEDIUM, HIGH
    reasoning: str
