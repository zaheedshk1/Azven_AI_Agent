from typing import List, Dict, Any, Optional
from datetime import datetime
from ..models.boq_models import BOQTrace

class BOQTraceEngine:
    """
    Generates explainable symbolic traces for BOQ and Cost decisions.
    """
    
    def generate_trace(self, operation: str, logic_steps: List[str], impact_score: float = 0.0) -> BOQTrace:
        return BOQTrace(
            operation=operation,
            logic_steps=logic_steps,
            impact_score=impact_score,
            timestamp=datetime.now()
        )

    def explain_item_cost(self, item_name: str, quantity: float, unit: str, material_cost: float, labor_cost: float, reasoning: List[str]) -> Dict[str, Any]:
        return {
            "item": item_name,
            "quantity": f"{quantity} {unit}",
            "material_cost": material_cost,
            "labor_cost": labor_cost,
            "total_cost": material_cost + labor_cost,
            "reasoning_trace": reasoning
        }
