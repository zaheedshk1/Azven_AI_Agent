from typing import List, Dict, Any
import uuid
from .recommendation_models import ArchitecturalRecommendation, RecommendationCategory, ImpactPrediction

class LayoutOptimizer:
    """Analyzes room proportions and spatial efficiency to suggest improvements."""
    def suggest_improvements(self, session_id: str, rooms: List[Dict[str, Any]]) -> List[ArchitecturalRecommendation]:
        recs = []
        for room in rooms:
            area = room.get("area", 0)
            width = room.get("width", 0)
            
            # 1. Inefficient Proportions (e.g., very long and narrow)
            if width > 0 and area > 0:
                length_m = area / (width / 1000.0) # assuming width in mm, area in sqm
                length_mm = length_m * 1000.0
                if length_mm > width * 3:
                    recs.append(ArchitecturalRecommendation(
                        recommendation_id=str(uuid.uuid4()),
                        session_id=session_id,
                        category=RecommendationCategory.LAYOUT,
                        priority="MEDIUM",
                        rank_score=0.6,
                        title="Optimize Room Proportions",
                        problem_detected=f"Room {room.get('id')} is excessively narrow ({width}mm vs {length_mm:.0f}mm).",
                        description="Long, narrow rooms are difficult to furnish and inefficient.",
                        affected_elements=[room.get("id")],
                        suggested_modification={"target_width": width * 1.5},
                        expected_improvement="Improved usability and furniture layout flexibility.",
                        impact=ImpactPrediction(efficiency_gain=0.3),
                        confidence_score=0.8
                    ))
        return recs
