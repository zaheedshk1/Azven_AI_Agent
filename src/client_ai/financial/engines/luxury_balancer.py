from typing import List, Dict, Any
from ..models.financial_models import ClientBudgetProfile, BudgetTier, UpgradeSuggestion, DowngradeSuggestion

class LuxuryBudgetBalancer:
    def __init__(self):
        pass

    def balance(self, profile: ClientBudgetProfile, desires: List[str]) -> Dict[str, Any]:
        """
        Balances luxury desires against the budget profile.
        """
        mismatches = []
        recommendations = []
        
        luxury_desires = self._filter_luxury_desires(desires)
        
        if profile.tier in [BudgetTier.ECONOMY, BudgetTier.MID_RANGE] and luxury_desires:
            for desire in luxury_desires:
                mismatches.append(f"High-end desire '{desire}' may exceed {profile.tier.value} budget.")
                
        # Prioritize luxury allocation to focal zones (Living, Master Bedroom)
        priorities = self._prioritize_allocation(luxury_desires)
        
        return {
            "mismatches": mismatches,
            "prioritized_allocation": priorities,
            "suggestions": self._generate_balancing_suggestions(profile, luxury_desires)
        }

    def _filter_luxury_desires(self, desires: List[str]) -> List[str]:
        luxury_keywords = ["marble", "teak", "imported", "automation", "chandelier", "premium"]
        return [d for d in desires if any(k in d.lower() for k in luxury_keywords)]

    def _prioritize_allocation(self, luxury_desires: List[str]) -> List[Dict[str, Any]]:
        # Focal zones get higher priority for luxury materials
        return [
            {"item": d, "zone": "Living Room", "priority": "HIGH"} for d in luxury_desires
        ]

    def _generate_balancing_suggestions(self, profile: ClientBudgetProfile, luxury_desires: List[str]) -> List[Any]:
        suggestions = []
        if profile.tier == BudgetTier.ECONOMY:
            for desire in luxury_desires:
                if "marble" in desire.lower():
                    suggestions.append(DowngradeSuggestion(
                        original_item="Italian Marble",
                        suggested_alternative="Large-format Vitrified Tiles",
                        cost_saving=500.0,
                        quality_impact="Moderate visual difference, high durability",
                        functional_preservation=True,
                        reasoning="Maintain aesthetics while staying within Economy budget."
                    ))
        return suggestions
