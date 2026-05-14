from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from enum import Enum
from datetime import datetime

class BudgetTier(str, Enum):
    ECONOMY = "ECONOMY"
    MID_RANGE = "MID_RANGE"
    PREMIUM = "PREMIUM"
    LUXURY = "LUXURY"
    ULTRA_LUXURY = "ULTRA_LUXURY"

class ExecutionType(str, Enum):
    CARPENTRY = "CARPENTRY"
    CIVIL = "CIVIL"
    ELECTRICAL = "ELECTRICAL"
    PAINTING = "PAINTING"
    FALSE_CEILING = "FALSE_CEILING"
    PLUMBING = "PLUMBING"
    MODULAR = "MODULAR"
    DECOR = "DECOR"

class BOQItem(BaseModel):
    item_id: str
    name: str
    category: str
    quantity: float
    unit: str # sqft, rft, sqm, nos, etc.
    material_cost: float
    labor_cost: float
    total_cost: float
    execution_type: ExecutionType
    specifications: List[str] = Field(default_factory=list)
    reasoning_trace: List[str] = Field(default_factory=list)

class RoomBOQ(BaseModel):
    room_id: str
    room_type: str
    items: List[BOQItem]
    subtotal: float

class ProjectBOQ(BaseModel):
    project_id: str
    rooms: List[RoomBOQ]
    category_totals: Dict[str, float]
    execution_totals: Dict[ExecutionType, float]
    total_material_cost: float
    total_labor_cost: float
    contingency_amount: float
    grand_total: float
    budget_tier: BudgetTier
    traces: List[BOQTrace] = Field(default_factory=list)
    timestamp: datetime = Field(default_factory=datetime.now)

class BOQTrace(BaseModel):
    trace_id: str = Field(default_factory=lambda: str(datetime.now().timestamp()))
    operation: str
    logic_steps: List[str]
    impact_score: float = 0.0
    timestamp: datetime = Field(default_factory=datetime.now)
