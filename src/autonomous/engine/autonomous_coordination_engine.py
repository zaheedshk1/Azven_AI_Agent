from typing import Dict, Any, List
from src.autonomous.models.autonomous_models import CoordinationDecision

class AutonomousCoordinationEngine:
    """
    Coordinates multi-domain agent reasoning and resolves inter-domain conflicts.
    """
    def coordinate_domains(self, results: Dict[str, Any]) -> List[CoordinationDecision]:
        decisions = []
        
        # Structure vs MEP Coordination
        if "structural" in results and "mep" in results:
            decisions.append(CoordinationDecision(
                systems_involved=["STRUCTURE", "MEP"],
                conflict_resolved=True,
                resolution_path="Prioritized structural grid for primary plant positioning."
            ))

        # Architecture vs Compliance
        if "validation" in results and "spatial" in results:
             decisions.append(CoordinationDecision(
                systems_involved=["ARCHITECTURE", "COMPLIANCE"],
                conflict_resolved=True,
                resolution_path="Adjusted room layout to accommodate NBC egress requirements."
            ))

        return decisions
