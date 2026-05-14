from typing import List, Dict, Any

class ConfidenceExplainer:
    """
    Explains why a certain confidence score was assigned to a decision.
    """
    
    def explain_confidence(self, score: float, metrics: Dict[str, Any]) -> Dict[str, Any]:
        """
        Provides reasons for the confidence level.
        """
        reasons = []
        
        # Rule density
        rule_count = metrics.get("rule_count", 0)
        if rule_count > 3:
            reasons.append(f"High rule coverage ({rule_count} rules matched).")
        elif rule_count > 0:
            reasons.append("Direct rule match found.")
        else:
            reasons.append("No direct rules matched; relying on heuristic/knowledge graph.")
            
        # Data quality
        if metrics.get("missing_data", []):
            reasons.append(f"Incomplete data: {', '.join(metrics['missing_data'])} missing.")
        else:
            reasons.append("Complete input data provided.")
            
        # Jurisdictional clarity
        if metrics.get("jurisdiction_conflict", False):
            reasons.append("Confidence reduced due to conflicting jurisdictional requirements.")
        else:
            reasons.append("Single jurisdictional source confirmed.")
            
        return {
            "confidence_score": score,
            "explanation": reasons,
            "interpretation": self._get_interpretation(score)
        }
        
    def _get_interpretation(self, score: float) -> str:
        if score >= 0.9: return "CERTAIN"
        if score >= 0.7: return "HIGH_CONFIDENCE"
        if score >= 0.5: return "MODERATE"
        return "LOW_CONFIDENCE"
