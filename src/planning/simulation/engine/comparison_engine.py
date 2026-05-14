from typing import Dict, Any, List

class ComparisonEngine:
    """
    Compares baseline vs modified layouts and generates deltas.
    """
    def compare(self, baseline: Dict[str, Any], modified: Dict[str, Any]) -> Dict[str, Any]:
        risk_delta = modified.get("overall_risk", 0) - baseline.get("overall_risk", 0)
        safety_delta = modified.get("safety_score", 0) - baseline.get("safety_score", 0)
        
        resilience_ranking = "STABLE"
        if risk_delta > 0.3:
            resilience_ranking = "DEGRADED"
        elif risk_delta < -0.1:
            resilience_ranking = "IMPROVED"
            
        return {
            "risk_delta": risk_delta,
            "safety_delta": safety_delta,
            "resilience_ranking": resilience_ranking,
            "optimization_delta": baseline.get("efficiency", 0) - modified.get("efficiency", 0)
        }
