from typing import List, Dict, Any
from ..models.optimization_models import CirculationScore, OptimizationRecommendation

class CirculationOptimizer:
    """
    Improves travel distances, evacuation paths, and bottlenecks.
    """
    def evaluate(self, paths: List[Dict[str, Any]]) -> CirculationScore:
        bottlenecks = []
        score = 100.0
        
        for path in paths:
            distance = path.get("distance_m", 0)
            max_dist = path.get("max_allowed_m", 30)
            width = path.get("width_mm", 1200)
            
            if distance > max_dist:
                bottlenecks.append(f"EXCESSIVE_TRAVEL_DISTANCE_{path.get('id')}")
                score -= 10.0
                
            if width < 1000:
                bottlenecks.append(f"NARROW_PATH_{path.get('id')}")
                score -= 15.0
                
            if path.get("obstructed", False):
                bottlenecks.append(f"PATH_OBSTRUCTION_{path.get('id')}")
                score -= 25.0

        return CirculationScore(
            score=max(0.0, score),
            bottlenecks=bottlenecks,
            evacuation_safety_index=score / 100.0
        )

    def generate_recommendations(self, score: CirculationScore) -> List[OptimizationRecommendation]:
        recs = []
        for b in score.bottlenecks:
            if "PATH_OBSTRUCTION" in b:
                recs.append(OptimizationRecommendation(
                    recommendation_id=f"CIRC_OBS_{b}",
                    type="SAFETY",
                    detection="Circulation obstruction (Emergency exit path blocked)",
                    impact="Reduced evacuation efficiency and safety risk",
                    recommendation="Reposition furniture or fixtures to clear the evacuation path",
                    priority="CRITICAL",
                    score_improvement=25.0
                ))
            elif "EXCESSIVE_TRAVEL_DISTANCE" in b:
                recs.append(OptimizationRecommendation(
                    recommendation_id=f"CIRC_DIST_{b}",
                    type="CIRCULATION",
                    detection="Excessive travel distance to exit",
                    impact="Potential safety delay during evacuation",
                    recommendation="Add an additional exit point or relocate rooms to shorten paths",
                    priority="HIGH",
                    score_improvement=10.0
                ))
        return recs
