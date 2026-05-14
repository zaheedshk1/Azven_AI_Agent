from typing import List, Dict, Any
from src.vendor_ai.coordination.models.coordination_models import ProcurementConsensus

class ProcurementDecisionEngine:
    def generate_consensus(self, item_id: str, agent_feedback: Dict[str, Dict[str, Any]]) -> ProcurementConsensus:
        """
        Generates consensus for a specific procurement item based on multi-agent feedback.
        """
        agent_scores = {}
        conflicts = []
        
        for agent, feedback in agent_feedback.items():
            score = feedback.get("score", 0.0)
            agent_scores[agent] = score
            if score < 0.5:
                conflicts.append(f"{agent} raised concerns: {feedback.get('reason', 'Low score')}")
                
        avg_score = sum(agent_scores.values()) / len(agent_scores) if agent_scores else 0
        
        is_approved = avg_score >= 0.7 and not any(s < 0.5 for s in agent_scores.values())
        
        recommendation = "APPROVE" if is_approved else "RENEGOTIATE"
        if not is_approved and avg_score > 0.5:
            recommendation = "SEEK_SUBSTITUTION"
            
        return ProcurementConsensus(
            item_id=item_id,
            agent_scores=agent_scores,
            consensus_score=avg_score,
            recommendation=recommendation,
            is_approved=is_approved,
            conflicts=conflicts
        )
