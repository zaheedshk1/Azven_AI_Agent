from typing import List, Dict, Any
from src.vendor_ai.recommendation.recommendation_trace_engine import RecommendationTraceEngine
from src.vendor_ai.recommendation.procurement_score_engine import ProcurementScoreEngine

class ProductRecommender:
    def __init__(self):
        self.trace_engine = RecommendationTraceEngine()
        self.score_engine = ProcurementScoreEngine()

    def recommend_products(self, context: Dict[str, Any], catalog: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Recommends products from a catalog based on client context.
        """
        logic = [f"Analyzing {len(catalog)} products for style '{context.get('style')}' and budget '{context.get('budget_tier')}'."]
        recommendations = []

        for product in catalog:
            score_data = self.score_engine.calculate_procurement_score(product, context)
            if score_data["final_score"] > 0.6:
                recommendations.append({
                    "product": product,
                    "score": score_data["final_score"],
                    "reasoning": score_data["trace"].logic_chain
                })

        # Sort by score
        recommendations.sort(key=lambda x: x["score"], reverse=True)
        
        logic.append(f"Identified {len(recommendations)} suitable products.")
        trace = self.trace_engine.generate_trace("PRODUCT_RECOMMENDATION", "MULTI", logic)

        return {
            "recommendations": recommendations,
            "trace": trace
        }
