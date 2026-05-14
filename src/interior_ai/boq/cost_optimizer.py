from typing import List
from ..models.estimation_models import CostOptimizationSuggestion
from ..models.boq_models import BudgetTier

class CostOptimizer:
    """
    Suggests cost-saving alternatives and luxury upgrades.
    """
    
    def suggest_optimizations(self, current_tier: BudgetTier) -> List[CostOptimizationSuggestion]:
        suggestions = []
        
        if current_tier == BudgetTier.LUXURY:
            suggestions.append(CostOptimizationSuggestion(
                original_item="Italian Marble",
                suggested_alternative="Premium Vitrified Tiles (Marble Finish)",
                cost_saving=300.0,
                impact_on_quality="MEDIUM",
                reasoning="Vitrified tiles offer similar aesthetic with much lower maintenance and material cost."
            ))
            suggestions.append(CostOptimizationSuggestion(
                original_item="Walnut Veneer",
                suggested_alternative="Premium Textured Laminate",
                cost_saving=100.0,
                impact_on_quality="LOW",
                reasoning="High-quality laminates can mimic veneer texture at half the price."
            ))
            
        elif current_tier == BudgetTier.MID_RANGE:
            suggestions.append(CostOptimizationSuggestion(
                original_item="False Ceiling (Full)",
                suggested_alternative="Peripheral Cove Ceiling",
                cost_saving=5000.0,
                impact_on_quality="MEDIUM",
                reasoning="Reducing gypsum area while maintaining ambient lighting effect."
            ))
            
        return suggestions
