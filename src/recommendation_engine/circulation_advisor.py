from typing import List, Dict, Any
import uuid
from .recommendation_models import ArchitecturalRecommendation, RecommendationCategory, ImpactPrediction

class CirculationAdvisor:
    """Analyzes circulation paths and corridor efficiency."""
    def suggest_improvements(self, session_id: str, topology: List[Dict[str, Any]]) -> List[ArchitecturalRecommendation]:
        recs = []
        # Find corridors in topology
        for rel in topology:
            if rel.get("type") == "CIRCULATION" or "CORRIDOR" in rel.get("id", "").upper():
                width = rel.get("width", 0)
                if 0 < width < 1200:
                    recs.append(ArchitecturalRecommendation(
                        recommendation_id=str(uuid.uuid4()),
                        session_id=session_id,
                        category=RecommendationCategory.CIRCULATION,
                        priority="HIGH",
                        rank_score=0.8,
                        title="Enhance Circulation Width",
                        problem_detected=f"Corridor {rel.get('id')} width ({width}mm) is restrictive.",
                        description="Narrow corridors hinder movement and may violate safety codes in high-occupancy scenarios.",
                        affected_elements=[rel.get("id")],
                        suggested_modification={"min_width": 1200},
                        expected_improvement="Smoother human flow and improved emergency egress.",
                        impact=ImpactPrediction(circulation_gain=0.5, compliance_gain=0.2),
                        confidence_score=0.9
                    ))
        return recs
