from typing import List, Dict, Any
from ..models.optimization_models import AccessibilityScore, OptimizationRecommendation

class AccessibilityOptimizer:
    """
    Improves wheelchair movement, turning radii, and barrier-free paths.
    """
    def evaluate(self, elements: List[Dict[str, Any]]) -> AccessibilityScore:
        violations = []
        score = 100.0
        
        for e in elements:
            if e.get("is_accessible_path", False):
                width = e.get("width_mm", 1200)
                if width < 1200:
                    violations.append(f"ACC_NARROW_PATH_{e.get('id')}")
                    score -= 10.0
                
                if e.get("has_steps", False):
                    violations.append(f"ACC_STEP_DETECTED_{e.get('id')}")
                    score -= 20.0
            
            if e.get("type") == "TURNING_SPACE":
                radius = e.get("radius_mm", 0)
                if radius < 1500:
                    violations.append(f"ACC_INSUFFICIENT_RADIUS_{e.get('id')}")
                    score -= 15.0

        return AccessibilityScore(
            score=max(0.0, score),
            violations=violations,
            barrier_free_index=score / 100.0
        )

    def generate_recommendations(self, score: AccessibilityScore) -> List[OptimizationRecommendation]:
        recs = []
        for v in score.violations:
            if "STEP_DETECTED" in v:
                recs.append(OptimizationRecommendation(
                    recommendation_id=f"ACC_STEP_{v}",
                    type="ACCESSIBILITY",
                    detection="Barrier detected on accessible path (step)",
                    impact="Blocks wheelchair access",
                    recommendation="Replace step with a ramp (max 1:12 slope)",
                    priority="HIGH",
                    score_improvement=20.0
                ))
            elif "RADIUS" in v:
                recs.append(OptimizationRecommendation(
                    recommendation_id=f"ACC_RAD_{v}",
                    type="ACCESSIBILITY",
                    detection="Insufficient wheelchair turning radius",
                    impact="Restricts movement for disabled users",
                    recommendation="Increase clear floor space to minimum 1500mm diameter",
                    priority="MEDIUM",
                    score_improvement=15.0
                ))
        return recs
