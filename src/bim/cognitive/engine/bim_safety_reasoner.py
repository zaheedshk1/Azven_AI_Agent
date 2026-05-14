from typing import List, Dict, Any
from ..models.cognitive_models import BIMRiskAssessment

class BIMSafetyReasoner:
    """
    Dedicated safety intelligence engine.
    """
    def analyze_safety(self, context: Dict[str, Any]) -> List[BIMRiskAssessment]:
        risks = []
        # Logical safety checks
        if context.get("occupancy") == "PUBLIC_ASSEMBLY" and context.get("fire_rating", 0) < 120:
            risks.append(BIMRiskAssessment(
                risk_category="FIRE_SAFETY",
                severity="CRITICAL",
                affected_systems=["ARCHITECTURE", "SAFETY"],
                root_cause="Insufficient fire rating for public assembly occupancy.",
                recommendation="Upgrade wall and floor fire ratings to 2 hours."
            ))
        
        if context.get("dead_end_length", 0) > 6000:
            risks.append(BIMRiskAssessment(
                risk_category="EGRESS_SAFETY",
                severity="HIGH",
                affected_systems=["CIRCULATION", "EGRESS"],
                root_cause="Excessive dead-end corridor length detected.",
                recommendation="Relocate exits to reduce dead-end travel distance."
            ))
            
        return risks
