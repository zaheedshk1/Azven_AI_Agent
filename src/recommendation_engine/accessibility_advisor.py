from typing import List, Dict, Any
import uuid
from .recommendation_models import ArchitecturalRecommendation, RecommendationCategory, ImpactPrediction

class AccessibilityAdvisor:
    """Ensures barrier-free design and universal accessibility."""
    def suggest_improvements(self, session_id: str, elements: List[Dict[str, Any]]) -> List[ArchitecturalRecommendation]:
        recs = []
        for el in elements:
            if el.get("type") == "DOOR":
                clear_width = el.get("clear_width", 0)
                if 0 < clear_width < 900:
                    recs.append(ArchitecturalRecommendation(
                        recommendation_id=str(uuid.uuid4()),
                        session_id=session_id,
                        category=RecommendationCategory.ACCESSIBILITY,
                        priority="HIGH",
                        rank_score=0.85,
                        title="Improve Door Accessibility",
                        problem_detected=f"Door {el.get('id')} clear width ({clear_width}mm) is below accessibility standards.",
                        description="Standard wheelchairs require at least 900mm clear opening.",
                        affected_elements=[el.get("id")],
                        suggested_modification={"min_clear_width": 900},
                        expected_improvement="Universal access for all users, including wheelchair users.",
                        impact=ImpactPrediction(compliance_gain=0.4, efficiency_gain=0.1),
                        confidence_score=0.95
                    ))
        return recs
