from typing import List, Dict, Any
from src.vendor_ai.services.procurement_recommendation_service import ProcurementRecommendationService
from src.vendor_ai.recommendation.recommendation_trace_engine import RecommendationTraceEngine

class ProcurementOrchestrator:
    def __init__(self):
        self.service = ProcurementRecommendationService()
        self.trace_engine = RecommendationTraceEngine()

    def generate_procurement_strategy(self, context: Dict[str, Any], catalogs: Dict[str, Any]) -> Dict[str, Any]:
        """
        Orchestrates full procurement recommendations.
        """
        logic = ["Initiating full procurement orchestration strategy."]
        
        # 1. Get Material recommendations
        materials = self.service.get_material_recommendations(context)
        logic.append("Generated material recommendations.")

        # 2. Get Product recommendations
        products = self.service.get_product_recommendations(context, catalogs.get("products", []))
        logic.append(f"Ranked {len(products.get('recommendations', []))} products.")

        # 3. Get Vendor recommendations
        vendors = self.service.get_vendor_recommendations(context, catalogs.get("vendors", []))
        logic.append(f"Ranked {len(vendors.get('recommendations', []))} vendors.")

        # 4. Resolve Vendor Conflicts (Simplified logic)
        top_vendors = vendors.get("recommendations", [])[:3]
        logic.append("Resolved vendor prioritization for top 3 partners.")

        # 5. Build trace
        trace = self.trace_engine.generate_trace("PROCUREMENT_ORCHESTRATION", "MULTI", logic)

        return {
            "materials": materials,
            "products": products,
            "vendors": vendors,
            "orchestration_trace": trace,
            "status": "SUCCESS"
        }
