from typing import List, Dict, Any
from ..models.recommendation_models import ClientRecommendation, RecommendationCategory, RecommendationPriority

class BudgetAwareAdvisor:
    def __init__(self):
        pass

    def filter_and_suggest(self, recommendations: List[ClientRecommendation], budget_tier: str) -> List[ClientRecommendation]:
        """
        Filters recommendations based on budget tier and adds financial suggestions.
        """
        filtered = []
        for rec in recommendations:
            if budget_tier == "ECONOMY" and rec.priority == RecommendationPriority.LOW:
                continue # Skip low-priority luxury for economy
            filtered.append(rec)
            
        # Add tier-specific financial guidance
        if budget_tier == "ECONOMY":
            filtered.append(ClientRecommendation(
                id="BU_001",
                title="Focal Luxury Strategy",
                description="Allocate 70% of material budget to Living Room and Master Bedroom to maximize perceived value.",
                category=RecommendationCategory.BUDGET_AWARE,
                priority=RecommendationPriority.HIGH,
                impact_score=0.9,
                feasibility_score=0.95,
                reasoning="Concentrating high-end materials in key zones creates a premium feel despite total budget constraints."
            ))
            
        elif budget_tier in ["LUXURY", "ULTRA_LUXURY"]:
            filtered.append(ClientRecommendation(
                id="BU_002",
                title="Phased Home Automation",
                description="Install core automation infrastructure now (Phase 1) and add peripheral devices later (Phase 2).",
                category=RecommendationCategory.BUDGET_AWARE,
                priority=RecommendationPriority.MEDIUM,
                impact_score=0.7,
                feasibility_score=0.85,
                reasoning="Ensures high-end infrastructure is integrated during civil work to avoid future wall damage."
            ))

        return filtered
