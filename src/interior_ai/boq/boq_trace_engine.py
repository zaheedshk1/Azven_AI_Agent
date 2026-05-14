from typing import List, Dict, Any, Optional
from datetime import datetime
from ..models.boq_models import BOQTrace

class BOQTraceEngine:
    """
    Generates explainable symbolic traces for BOQ and quantity estimations.
    """
    
    def create_trace(self, operation: str, logic_steps: List[str], impact_score: float = 1.0) -> BOQTrace:
        return BOQTrace(
            operation=operation,
            logic_steps=logic_steps,
            impact_score=impact_score,
            timestamp=datetime.now()
        )

    def explain_calculation(self, item_name: str, quantity: float, unit: str, steps: List[str]) -> Dict[str, Any]:
        return {
            "item": item_name,
            "quantity": f"{quantity:.2f} {unit}",
            "reasoning_trace": steps
        }
