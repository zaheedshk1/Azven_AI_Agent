from typing import List, Dict, Any
from src.vendor_ai.recommendation.recommendation_trace_engine import RecommendationTraceEngine
from src.vendor_ai.ontology.vendor_ontology import MaterialTaxonomy

class MaterialRecommender:
    def __init__(self):
        self.trace_engine = RecommendationTraceEngine()

    def recommend_materials(self, context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Recommends materials based on activity, style, and budget.
        """
        style = context.get("style", "").upper()
        budget = context.get("budget_tier", "").upper()
        room_type = context.get("room_type", "").upper()
        
        logic = []
        materials = []

        if "KITCHEN" in room_type:
            materials.append({"name": "Quartz", "category": "NATURAL_STONE", "reason": "Non-porous, durable for kitchen use."})
            logic.append("Recommended Quartz for kitchen due to high durability requirements.")
        
        if "LUXURY" in budget or "ITALIAN" in style:
            materials.append({"name": "Statuario Marble", "category": "NATURAL_STONE", "reason": "High-end luxury aesthetic."})
            materials.append({"name": "Natural Veneer", "category": "SURFACE_FINISHES", "reason": "Premium finish for furniture."})
            logic.append("Prioritized luxury materials (Marble, Veneer) for luxury budget.")

        if "MOISTURE" in context.get("special_requirements", []):
            materials.append({"name": "HDHMR", "category": "WOOD_DERIVATIVES", "reason": "High moisture resistance."})
            logic.append("Added moisture-resistant materials based on special requirements.")

        trace = self.trace_engine.generate_trace("MATERIAL_RECOMMENDATION", room_type or "GENERAL", logic)

        return {
            "recommended_materials": materials,
            "trace": trace
        }
