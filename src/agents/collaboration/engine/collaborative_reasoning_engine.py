from typing import List, Dict, Any
from ..models.collaboration_models import CollaborativeInsight

class CollaborativeReasoningEngine:
    """
    Synthesizes multiple agent outputs into unified building intelligence.
    """
    def generate_collaborative_insights(self, agent_outputs: Dict[str, Any]) -> List[CollaborativeInsight]:
        insights = []
        
        # Example logic: If Compliance fails and Cost is high
        compliance = agent_outputs.get("validation", {})
        cost = agent_outputs.get("cost", {})
        spatial = agent_outputs.get("spatial", {})
        bim = agent_outputs.get("bim_cognitive", {})

        if compliance.get("verdict") == "FAIL" and cost.get("estimated_total", 0) > 10000:
            insights.append(CollaborativeInsight(
                insight_type="COMPLIANCE_COST_CRITICAL",
                contributing_agents=["validation", "cost"],
                conclusion="High-cost compliance failure detected.",
                recommendation="Evaluate alternative spatial layouts to reduce structural/compliance costs.",
                evidence={"compliance": compliance, "cost": cost}
            ))

        if spatial.get("efficiency_score", 1.0) < 0.7 and bim.get("occupancy", {}).get("evacuation_adequacy") == "INSUFFICIENT":
            insights.append(CollaborativeInsight(
                insight_type="SPATIAL_SAFETY_RISK",
                contributing_agents=["spatial", "bim_cognitive"],
                conclusion="Inefficient space planning is compromising building safety.",
                recommendation="Redesign primary circulation paths to improve both efficiency and evacuation capacity.",
                evidence={"spatial": spatial, "bim": bim}
            ))

        return insights
