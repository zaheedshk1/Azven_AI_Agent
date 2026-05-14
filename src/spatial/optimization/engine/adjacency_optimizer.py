from typing import List, Dict, Any
from ..models.optimization_models import AdjacencyScore, OptimizationRecommendation

class AdjacencyOptimizer:
    """
    Improves room adjacency and functional relationships.
    """
    def evaluate(self, relationships: List[Dict[str, Any]]) -> AdjacencyScore:
        conflicts = []
        score = 100.0
        
        for rel in relationships:
            type_a = rel.get("type_a")
            type_b = rel.get("type_b")
            distance = rel.get("distance_m", 1.0)
            
            # Adjacency rules
            if type_a == "KITCHEN" and type_b == "DINING" and distance > 5.0:
                conflicts.append("KITCHEN_DINING_DISTANCE")
                score -= 15.0
            
            if type_a == "BEDROOM" and type_b == "LIVING" and rel.get("relation") == "DIRECT_OPENING":
                conflicts.append("BEDROOM_LIVING_PRIVACY")
                score -= 20.0

        return AdjacencyScore(
            score=max(0.0, score),
            conflicts=conflicts,
            optimization_potential=len(conflicts) * 10.0
        )

    def generate_recommendations(self, score: AdjacencyScore) -> List[OptimizationRecommendation]:
        recs = []
        for conflict in score.conflicts:
            if conflict == "KITCHEN_DINING_DISTANCE":
                recs.append(OptimizationRecommendation(
                    recommendation_id="ADJ_001",
                    type="ADJACENCY",
                    detection="Functional adjacency inefficiency (Kitchen far from Dining)",
                    impact="Increased circulation distance for daily tasks",
                    recommendation="Relocate dining area adjacent to kitchen or provide service hatch",
                    priority="MEDIUM",
                    score_improvement=18.0
                ))
            elif conflict == "BEDROOM_LIVING_PRIVACY":
                recs.append(OptimizationRecommendation(
                    recommendation_id="ADJ_002",
                    type="ZONING",
                    detection="Privacy zoning weakness (Bedroom connected to Living)",
                    impact="Poor acoustic and visual privacy separation",
                    recommendation="Add a transition foyer or small corridor to buffer the bedroom",
                    priority="HIGH",
                    score_improvement=22.0
                ))
        return recs
