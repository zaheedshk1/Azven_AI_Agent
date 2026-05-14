from typing import List, Dict, Any
from src.vendor_ai.recommendation.recommendation_trace_engine import RecommendationTraceEngine
from src.vendor_ai.ontology.vendor_ontology import BrandHierarchy

class BrandRecommender:
    def __init__(self):
        self.trace_engine = RecommendationTraceEngine()

    def recommend_brands(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Recommends brands based on budget tier and style.
        """
        target_tier = context.get("budget_tier", "MID-RANGE").upper()
        category = context.get("category", "").upper()
        
        logic = []
        brands = []

        mapping = {
            "LUXURY": "LUXURY",
            "PREMIUM": "PREMIUM",
            "MID-RANGE": "PREMIUM",
            "ECONOMY": "BUDGET"
        }
        
        lookup_tier = mapping.get(target_tier, "BUDGET")
        
        for tier_enum, brand_list in BrandHierarchy.TIERS.items():
            if tier_enum.name == lookup_tier:
                brands.extend([{"name": b, "tier": tier_enum.name} for b in brand_list])
                logic.append(f"Retrieved brands for tier {tier_enum.name}.")

        trace = self.trace_engine.generate_trace("BRAND_RECOMMENDATION", category or "GENERAL", logic)

        return {
            "recommended_brands": brands,
            "trace": trace
        }
