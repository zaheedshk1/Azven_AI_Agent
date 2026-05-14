from typing import List, Dict, Any
from ..models.boq_models import BudgetTier

class CostHookEngine:
    """
    Symbolic pricing architecture hooks for interior design tiers.
    """
    
    def get_tier_multipliers(self) -> Dict[BudgetTier, float]:
        return {
            BudgetTier.ECONOMY: 1.0,
            BudgetTier.MID_RANGE: 1.8,
            BudgetTier.PREMIUM: 3.5,
            BudgetTier.LUXURY: 7.0,
            BudgetTier.ULTRA_LUXURY: 15.0
        }

    def get_symbolic_base_rate(self, item_id: str) -> float:
        # Returns a symbolic base rate (e.g. for ECONOMY tier)
        rates = {
            "flooring": 80.0,
            "paint": 25.0,
            "gypsum": 60.0,
            "wardrobe": 1200.0, # Per sqft of front area
            "bed": 25000.0, # Per nos
            "spotlight": 450.0
        }
        
        for key, val in rates.items():
            if key in item_id.lower():
                return val
        
        return 100.0 # Default
