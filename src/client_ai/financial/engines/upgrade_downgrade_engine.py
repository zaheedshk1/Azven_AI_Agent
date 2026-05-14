from typing import List, Dict, Any
from ..models.financial_models import UpgradeSuggestion, DowngradeSuggestion, BudgetTier

class UpgradeDowngradeEngine:
    def __init__(self):
        pass

    def suggest_changes(self, tier: BudgetTier, selected_items: List[str]) -> Dict[str, Any]:
        upgrades = []
        downgrades = []
        
        for item in selected_items:
            if tier in [BudgetTier.LUXURY, BudgetTier.ULTRA_LUXURY]:
                # Suggest upgrades for high-end tiers
                if "lighting" in item.lower():
                    upgrades.append(UpgradeSuggestion(
                        original_item=item,
                        suggested_upgrade="Smart Dimmable Cove Lighting",
                        cost_delta=15000.0,
                        roi_impact=0.8,
                        visual_impact="High - transforms mood",
                        reasoning="Enhance luxury perception with smart lighting."
                    ))
            
            if tier in [BudgetTier.ECONOMY, BudgetTier.MID_RANGE]:
                # Suggest downgrades/substitutions for budget tiers
                if "teak" in item.lower():
                    downgrades.append(DowngradeSuggestion(
                        original_item=item,
                        suggested_alternative="Premium Laminate with Wood Finish",
                        cost_saving=25000.0,
                        quality_impact="Minor visual difference, highly durable",
                        functional_preservation=True,
                        reasoning="Reduce cost significantly while preserving wooden aesthetic."
                    ))
                elif "marble" in item.lower():
                    downgrades.append(DowngradeSuggestion(
                        original_item=item,
                        suggested_alternative="Nano-coated Vitrified Tiles",
                        cost_saving=40000.0,
                        quality_impact="Different texture, same durability",
                        functional_preservation=True,
                        reasoning="Optimizing floor cost for mid-range budget."
                    ))
                    
        return {
            "upgrades": upgrades,
            "downgrades": downgrades
        }
