from typing import List, Dict, Any
from src.vendor_ai.recommendation.product_recommender import ProductRecommender
from src.vendor_ai.recommendation.material_recommender import MaterialRecommender
from src.vendor_ai.recommendation.vendor_recommender import VendorRecommender
from src.vendor_ai.recommendation.brand_recommender import BrandRecommender
from src.vendor_ai.recommendation.compatibility_engine import CompatibilityEngine
from src.vendor_ai.recommendation.procurement_score_engine import ProcurementScoreEngine
from src.vendor_ai.recommendation.substitution_engine import SubstitutionEngine

class ProcurementRecommendationService:
    def __init__(self):
        self.product_recommender = ProductRecommender()
        self.material_recommender = MaterialRecommender()
        self.vendor_recommender = VendorRecommender()
        self.brand_recommender = BrandRecommender()
        self.compatibility_engine = CompatibilityEngine()
        self.score_engine = ProcurementScoreEngine()
        self.substitution_engine = SubstitutionEngine()

    def get_product_recommendations(self, context: Dict[str, Any], catalog: List[Dict[str, Any]]) -> Dict[str, Any]:
        return self.product_recommender.recommend_products(context, catalog)

    def get_material_recommendations(self, context: Dict[str, Any]) -> Dict[str, Any]:
        return self.material_recommender.recommend_materials(context)

    def get_vendor_recommendations(self, context: Dict[str, Any], vendors: List[Dict[str, Any]]) -> Dict[str, Any]:
        return self.vendor_recommender.recommend_vendors(context, vendors)

    def get_brand_recommendations(self, context: Dict[str, Any]) -> Dict[str, Any]:
        return self.brand_recommender.recommend_brands(context)

    def analyze_compatibility(self, product_a: Dict[str, Any], product_b: Dict[str, Any]) -> Dict[str, Any]:
        return self.compatibility_engine.check_compatibility(product_a, product_b)

    def calculate_score(self, product: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        return self.score_engine.calculate_procurement_score(product, context)

    def suggest_substitutions(self, product: Dict[str, Any], goal: str = "COST_OPTIMIZATION") -> Dict[str, Any]:
        return self.substitution_engine.find_substitutions(product, goal)
