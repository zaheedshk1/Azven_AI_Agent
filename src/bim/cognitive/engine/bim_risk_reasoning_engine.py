from typing import List, Dict, Any
from ..models.cognitive_models import BIMRiskAssessment

class BIMRiskReasoningEngine:
    """
    Generates holistic building-wide risk intelligence.
    """
    def __init__(self):
        self.risk_patterns = {
            "FIRE": {
                "severity": "CRITICAL",
                "systems": ["SAFETY", "EGRESS", "ARCHITECTURE"],
                "recommendation": "Increase exit width or add secondary egress route."
            },
            "ACCESSIBILITY": {
                "severity": "HIGH",
                "systems": ["CIRCULATION", "ARCHITECTURE"],
                "recommendation": "Ensure 1500mm turning radius and ramp gradients < 1:12."
            },
            "STRUCTURAL": {
                "severity": "CRITICAL",
                "systems": ["STRUCTURE", "MEP", "ARCHITECTURE"],
                "recommendation": "Coordinate heavy MEP plant locations with structural grid."
            },
            "OPERATIONAL": {
                "severity": "MEDIUM",
                "systems": ["MEP", "OPERATIONS"],
                "recommendation": "Provide clear 600mm access space around all utility stacks."
            }
        }

    def evaluate_risks(self, context: Dict[str, Any]) -> List[BIMRiskAssessment]:
        risks = []
        # Logical risk inference based on context
        occupancy = context.get("occupancy", "RESIDENTIAL").upper()
        if occupancy in ["PUBLIC_ASSEMBLY", "HIGH_RISE"]:
            risks.append(BIMRiskAssessment(
                risk_category="FIRE",
                severity="CRITICAL",
                affected_systems=self.risk_patterns["FIRE"]["systems"],
                root_cause=f"High-density {occupancy} increases evacuation complexity.",
                recommendation=self.risk_patterns["FIRE"]["recommendation"]
            ))

        violations = context.get("violations", [])
        for violation in violations:
            v_upper = violation.upper()
            if "BARRIER" in v_upper or "RAMP" in v_upper:
                risks.append(BIMRiskAssessment(
                    risk_category="ACCESSIBILITY",
                    severity="HIGH",
                    affected_systems=self.risk_patterns["ACCESSIBILITY"]["systems"],
                    root_cause="Physical barriers detected in primary circulation paths.",
                    recommendation=self.risk_patterns["ACCESSIBILITY"]["recommendation"]
                ))
            if "MEP" in v_upper or "DUCT" in v_upper:
                risks.append(BIMRiskAssessment(
                    risk_category="OPERATIONAL",
                    severity="MEDIUM",
                    affected_systems=self.risk_patterns["OPERATIONAL"]["systems"],
                    root_cause="MEP routing conflicts reduce maintainability.",
                    recommendation=self.risk_patterns["OPERATIONAL"]["recommendation"]
                ))

        return risks
