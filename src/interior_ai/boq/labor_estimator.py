from typing import Dict
from ..models.boq_models import ExecutionType

class LaborEstimator:
    """
    Estimates labor costs based on execution complexity.
    """
    
    def __init__(self, labor_rates: Dict[ExecutionType, float]):
        self.labor_rates = labor_rates

    def estimate_item_labor(self, execution_type: ExecutionType, quantity: float, complexity: str = "STANDARD") -> float:
        base_rate = self.labor_rates.get(execution_type, 0.0)
        multiplier = 1.0
        
        if complexity == "COMPLEX":
            multiplier = 1.5
        elif complexity == "PREMIUM":
            multiplier = 2.0
        elif complexity == "SIMPLE":
            multiplier = 0.8
            
        return quantity * base_rate * multiplier
