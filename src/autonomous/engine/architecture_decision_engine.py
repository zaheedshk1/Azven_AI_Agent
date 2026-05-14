import uuid
from typing import List, Dict, Any
from src.autonomous.models.autonomous_models import DesignRecommendation, AutonomousRisk, AutonomousDecision

class ArchitectureDecisionEngine:
    """
    Final decision engine that selects the best architectural path.
    """
    def make_final_decisions(self, recommendations: List[DesignRecommendation], risks: List[AutonomousRisk]) -> List[AutonomousDecision]:
        decisions = []
        
        # Decide to apply CRITICAL recommendations immediately
        for rec in recommendations:
            if rec.priority == "CRITICAL":
                decisions.append(AutonomousDecision(
                    decision_id=f"DEC_{uuid.uuid4().hex[:8]}",
                    agent_id="ArchitectureDecisionEngine",
                    reasoning_chain=["Applied critical recommendation to resolve validation failure."],
                    outcome=f"IMPLEMENTED: {rec.description}",
                    impact="High: Ensures minimum legal compliance."
                ))
                
        return decisions
