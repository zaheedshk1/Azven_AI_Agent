from typing import List, Dict, Any
from ..models.optimization_models import OptimizationRecommendation

class ZoningOptimizer:
    """
    Improves public/private zoning and functional transitions.
    """
    def evaluate_zoning(self, elements: List[Dict[str, Any]]) -> float:
        # Dummy logic for zoning score
        score = 100.0
        private_rooms = [e for e in elements if e.get("zone") == "PRIVATE"]
        public_rooms = [e for e in elements if e.get("zone") == "PUBLIC"]
        
        # Check for buffer/transition
        # (Symbolic representation)
        has_buffer = any(e.get("type") == "FOYER" for e in elements)
        
        if not has_buffer and private_rooms and public_rooms:
            score -= 10.0
            
        return max(0.0, score)

    def generate_recommendations(self, score: float) -> List[OptimizationRecommendation]:
        recs = []
        if score < 100.0:
            recs.append(OptimizationRecommendation(
                recommendation_id="ZON_001",
                type="ZONING",
                detection="Direct transition from Public to Private zone",
                impact="Reduced privacy for sensitive areas",
                recommendation="Introduce a transition foyer or small hallway to create a symbolic buffer",
                priority="MEDIUM",
                score_improvement=10.0
            ))
        return recs
