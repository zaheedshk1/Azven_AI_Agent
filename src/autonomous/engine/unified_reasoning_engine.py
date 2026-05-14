from typing import List, Dict, Any
from src.autonomous.models.autonomous_models import DesignRecommendation, AutonomousRisk

class UnifiedReasoningEngine:
    """
    Synthesizes intelligence from all architectural domains into unified conclusions.
    """
    def synthesize_intelligence(self, domain_results: Dict[str, Any]) -> Dict[str, Any]:
        recommendations = []
        risks = []
        traces = []
        
        # 1. Compliance + Spatial Synergy
        validation = domain_results.get("validation", {})
        spatial = domain_results.get("spatial", {})
        if validation.get("verdict") == "FAIL" and "corridor" in str(validation.get("reason")).lower():
            recommendations.append(DesignRecommendation(
                category="SPATIAL_COMPLIANCE",
                description="Increase primary corridor width to 1200mm.",
                rationale="Required to resolve NBC egress width violation detected during validation.",
                priority="CRITICAL"
            ))
            traces.append("Compliance failure triggered spatial redesign recommendation.")

        # 2. BIM + Safety Synergy
        bim = domain_results.get("bim_cognitive", {})
        if bim.get("occupancy", {}).get("evacuation_adequacy") == "INSUFFICIENT":
            risks.append(AutonomousRisk(
                risk_type="FIRE_SAFETY",
                severity="CRITICAL",
                description="High-density occupancy exceeds current exit capacity.",
                affected_systems=["EGRESS", "ARCHITECTURE"]
            ))
            recommendations.append(DesignRecommendation(
                category="SAFETY_OPTIMIZATION",
                description="Relocate stair core to minimize dead-end travel distances.",
                rationale="BIM cognition identified evacuation bottlenecks in the current layout.",
                priority="HIGH"
            ))
            traces.append("BIM occupancy intelligence identified fire safety risks.")

        # 3. Cost Impact Synthesis
        cost = domain_results.get("cost", {})
        cost_impact = "LOW"
        if cost.get("estimated_total", 0) > 50000:
            cost_impact = "HIGH"
        elif cost.get("estimated_total", 0) > 10000:
            cost_impact = "MEDIUM"

        return {
            "recommendations": recommendations,
            "risks": risks,
            "cost_impact": cost_impact,
            "traces": traces,
            "confidence": 0.92 # Deterministic symbolic confidence
        }
