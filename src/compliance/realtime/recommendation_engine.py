from typing import List
from .compliance_models import ComplianceViolation

class ComplianceRecommendationEngine:
    """
    Generates intelligent architectural recommendations to resolve compliance violations.
    """
    def __init__(self):
        pass

    def generate_recommendations(self, violations: List[ComplianceViolation]) -> List[Dict[str, Any]]:
        recommendations = []
        for v in violations:
            rec = self._get_specific_recommendation(v)
            recommendations.append({
                "violation_id": v.violation_id,
                "rule_id": v.rule_id,
                "action": rec["action"],
                "description": rec["description"],
                "priority": "HIGH" if v.severity in ["HIGH", "CRITICAL"] else "MEDIUM"
            })
        return recommendations

    def _get_specific_recommendation(self, v: ComplianceViolation) -> Dict[str, str]:
        # Intelligent logic to suggest specific fixes
        if "corridor_width" in v.rule_id:
            return {
                "action": "WIDEN_CORRIDOR",
                "description": f"Increase corridor width from {v.measured_value}mm to at least 1000mm (or 1200mm for commercial)."
            }
        elif "room_area" in v.rule_id:
            return {
                "action": "RESIZE_ROOM",
                "description": "Increase room area by moving bounding walls to meet minimum habitable area requirements."
            }
        elif "room_width" in v.rule_id:
            return {
                "action": "MOVE_WALL",
                "description": "Adjust room dimensions. Minimum habitable room width should be 2400mm."
            }
        
        return {
            "action": "ADJUST_GEOMETRY",
            "description": v.recommendation
        }
