from typing import Dict, Any, List
from ..models.financial_models import BudgetTier, ClientBudgetProfile
from ..heuristics.budget_heuristics import BUDGET_TIERS, UNIT_COSTS

class BudgetSegmentationEngine:
    def __init__(self):
        pass

    def classify_client(self, client_data: Dict[str, Any]) -> ClientBudgetProfile:
        """
        Classifies client into budget tiers based on questionnaire, preferences, and area.
        """
        client_id = client_data.get("client_id", "unknown")
        total_budget = client_data.get("total_budget", 0)
        project_area = client_data.get("project_area", 1000) # sqft
        
        cost_per_sqft = total_budget / project_area if project_area > 0 else 0
        
        tier = self._determine_tier(cost_per_sqft)
        spending_comfort = self._calculate_spending_comfort(client_data)
        luxury_tendency = self._infer_luxury_tendency(client_data)
        
        tier_logic = [
            f"Cost per sqft: {cost_per_sqft:.2f}",
            f"Total budget: {total_budget}",
            f"Project area: {project_area}",
            f"Detected tier: {tier.value}"
        ]
        
        if luxury_tendency > 0.7:
            tier_logic.append("High luxury tendency detected from material preferences.")
            
        return ClientBudgetProfile(
            client_id=client_id,
            tier=tier,
            spending_comfort=spending_comfort,
            luxury_tendency=luxury_tendency,
            affordability_limit=total_budget * 1.1, # 10% buffer
            tier_logic=tier_logic
        )

    def _determine_tier(self, cost_per_sqft: float) -> BudgetTier:
        if cost_per_sqft >= 15000:
            return BudgetTier.ULTRA_LUXURY
        elif cost_per_sqft >= 8000:
            return BudgetTier.LUXURY
        elif cost_per_sqft >= 4500:
            return BudgetTier.PREMIUM
        elif cost_per_sqft >= 2500:
            return BudgetTier.MID_RANGE
        else:
            return BudgetTier.ECONOMY

    def _calculate_spending_comfort(self, client_data: Dict[str, Any]) -> float:
        # Placeholder logic: higher budget usually means higher comfort, 
        # but also depends on how much they bargained in questionnaire
        budget = client_data.get("total_budget", 0)
        if budget > 10000000: # 1Cr+
            return 0.9
        if budget > 5000000:
            return 0.7
        return 0.5

    def _infer_luxury_tendency(self, client_data: Dict[str, Any]) -> float:
        # Check preferences for luxury keywords or materials
        preferences = client_data.get("preferences", {})
        materials = preferences.get("materials", [])
        
        luxury_items = ["Italian Marble", "Solid Teak", "Imported Hardware", "Automation"]
        matches = len([m for m in materials if m in luxury_items])
        
        if not materials:
            return 0.3
            
        return min(1.0, (matches / len(materials)) + 0.2 if matches > 0 else 0.2)
