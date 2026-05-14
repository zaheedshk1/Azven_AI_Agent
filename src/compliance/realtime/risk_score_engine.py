from typing import List
from .compliance_models import ComplianceViolation, RoomRiskScore

class RiskScoreEngine:
    """
    Calculates risk scores for rooms and the overall project based on violations.
    """
    def __init__(self):
        self.severity_weights = {
            "LOW": 0.1,
            "MEDIUM": 0.3,
            "HIGH": 0.7,
            "CRITICAL": 1.0
        }

    def calculate_room_score(self, room_id: str, violations: List[ComplianceViolation]) -> RoomRiskScore:
        if not violations:
            return RoomRiskScore(room_id=room_id, score=0.0, violation_count=0, critical_violations=0)
            
        total_weight = 0.0
        critical_count = 0
        
        for v in violations:
            total_weight += self.severity_weights.get(v.severity, 0.5)
            if v.severity in ["HIGH", "CRITICAL"]:
                critical_count += 1
                
        # Normalize score (capped at 1.0)
        score = min(1.0, total_weight / (len(violations) if len(violations) > 0 else 1))
        
        # Adjust score if there are critical violations
        if critical_count > 0:
            score = max(score, 0.5 + (critical_count * 0.1))
            
        return RoomRiskScore(
            room_id=room_id,
            score=min(1.0, score),
            violation_count=len(violations),
            critical_violations=critical_count
        )

    def calculate_overall_score(self, room_scores: List[RoomRiskScore]) -> float:
        if not room_scores:
            return 0.0
            
        total_score = sum(rs.score for rs in room_scores)
        return min(1.0, total_score / len(room_scores))
