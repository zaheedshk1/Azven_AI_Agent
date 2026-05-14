from typing import List, Dict, Any
from ..models.interior_models import InteriorRoomState
from ..models.boq_models import BudgetTier

class LuxuryScoreEngine:
    """
    Evaluates the luxury quality of an interior design based on materials, 
    lighting, spatial depth, and focal hierarchy.
    """
    
    def calculate_score(self, room_state: InteriorRoomState, budget_tier: BudgetTier) -> float:
        score = 0.0
        
        # 1. Budget Tier factor
        tier_weights = {
            BudgetTier.ECONOMY: 0.2,
            BudgetTier.MID_RANGE: 0.5,
            BudgetTier.PREMIUM: 0.8,
            BudgetTier.LUXURY: 0.95,
            BudgetTier.ULTRA_LUXURY: 1.0
        }
        score += tier_weights.get(budget_tier, 0.5) * 40 # Up to 40 points
        
        # 2. Material Sophistication (Symbolic)
        materials = room_state.metadata.get("materials", [])
        premium_count = sum(1 for m in materials if any(p in m.upper() for p in ["MARBLE", "VENEER", "ITALIAN", "PREMIUM", "VELVET"]))
        score += min(20, premium_count * 5)
        
        # 3. Lighting Depth
        lighting = room_state.metadata.get("lighting", {})
        if lighting.get("has_cove"): score += 10
        if lighting.get("has_accent"): score += 10
        if lighting.get("has_dimmers"): score += 5
        
        # 4. Spatial Openness
        area = room_state.area_sqm
        if area > 30: score += 15
        elif area > 20: score += 10
        elif area > 10: score += 5
        
        return min(100.0, score)
