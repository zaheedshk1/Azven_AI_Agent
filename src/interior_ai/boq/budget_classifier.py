from ..models.boq_models import BudgetTier

class BudgetClassifier:
    """
    Classifies projects into budget tiers and adapts material choices.
    """
    
    def classify_budget(self, budget_per_sqft: float) -> BudgetTier:
        if budget_per_sqft < 1000:
            return BudgetTier.ECONOMY
        elif budget_per_sqft < 2500:
            return BudgetTier.MID_RANGE
        elif budget_per_sqft < 5000:
            return BudgetTier.PREMIUM
        elif budget_per_sqft < 10000:
            return BudgetTier.LUXURY
        else:
            return BudgetTier.ULTRA_LUXURY

    def get_material_choice(self, category: str, tier: BudgetTier) -> str:
        mapping = {
            "FLOORING": {
                BudgetTier.ECONOMY: "vitrified_tiles_basic",
                BudgetTier.MID_RANGE: "vitrified_tiles",
                BudgetTier.PREMIUM: "hardwood_oak",
                BudgetTier.LUXURY: "marble_italian",
                BudgetTier.ULTRA_LUXURY: "marble_italian"
            },
            "WALL_FINISH": {
                BudgetTier.ECONOMY: "paint_emulsion",
                BudgetTier.MID_RANGE: "laminate_1mm",
                BudgetTier.PREMIUM: "veneer_walnut",
                BudgetTier.LUXURY: "veneer_walnut",
                BudgetTier.ULTRA_LUXURY: "veneer_walnut"
            }
        }
        return mapping.get(category, {}).get(tier, "default_material")
