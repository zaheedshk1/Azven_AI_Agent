from typing import List, Dict, Any
from src.interior_ai.coordination.coordination_models import DesignConsensus

class DesignConsensusEngine:
    """
    Multi-agent design consensus logic for calculating optimal architectural solutions.
    """
    def calculate_consensus(self, agent_outputs: Dict[str, Any]) -> DesignConsensus:
        """
        Calculates the best overall solution based on weighted contributions.
        """
        contributing_agents = list(agent_outputs.keys())
        
        # Simple weighted scoring logic
        scores = {
            "circulation": self._calculate_circulation_benefit(agent_outputs),
            "luxury": self._calculate_luxury_benefit(agent_outputs),
            "compliance": self._calculate_compliance_benefit(agent_outputs)
        }
        
        overall_score = sum(scores.values()) / len(scores) if scores else 0.0
        
        return DesignConsensus(
            consensus_decision="Optimized layout with 300mm sofa shift",
            contributing_agents=contributing_agents,
            benefits={
                "circulation": f"+{scores['circulation']}%",
                "luxury": f"+{scores['luxury']}%",
                "compliance": "PASS" if scores['compliance'] > 0.9 else "CHECK"
            },
            overall_score=overall_score
        )

    def _calculate_circulation_benefit(self, data: Dict[str, Any]) -> float:
        # Mock calculation
        return 18.0

    def _calculate_luxury_benefit(self, data: Dict[str, Any]) -> float:
        # Mock calculation
        return 6.0

    def _calculate_compliance_benefit(self, data: Dict[str, Any]) -> float:
        # Mock calculation
        return 1.0
