import uuid
from typing import List, Dict, Any, Optional
from src.reasoning.conflicts.models.arbitration_model import ArbitrationModel

class ArbitrationEngine:
    """
    Arbitrates between competing architectural priorities.
    Hierarchy: LIFE_SAFETY > LEGAL_COMPLIANCE > ACCESSIBILITY > EVACUATION > USABLE_AREA > COST
    """
    PRIORITIES = {
        "LIFE_SAFETY": 100,
        "LEGAL_COMPLIANCE": 90,
        "ACCESSIBILITY": 80,
        "EVACUATION": 70,
        "USABLE_AREA": 50,
        "COST": 30,
        "AESTHETICS": 10
    }

    @classmethod
    def arbitrate(cls, competing_priorities: List[str]) -> ArbitrationModel:
        trace = []
        trace.append(f"Starting arbitration for: {competing_priorities}")
        
        # Sort by weight descending
        sorted_p = sorted(
            competing_priorities, 
            key=lambda x: cls.PRIORITIES.get(x.upper(), 0), 
            reverse=True
        )
        
        winner = sorted_p[0]
        trace.append(f"Highest weight priority identified: {winner} (Weight: {cls.PRIORITIES.get(winner.upper(), 0)})")
        
        decision_logic = f"Prioritizing {winner} as it carries the highest structural/safety weight in the current context."
        
        return ArbitrationModel(
            arbitration_id=str(uuid.uuid4()),
            competing_priorities=competing_priorities,
            winning_priority=winner,
            decision_logic=decision_logic,
            arbitration_trace=trace,
            confidence=0.95
        )
