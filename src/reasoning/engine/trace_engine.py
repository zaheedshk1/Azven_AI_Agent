import uuid
from typing import List, Dict, Any, Optional
from src.reasoning.models.trace_model import TraceModel

class TraceEngine:
    """
    Generates a traceable decision chain for validation results.
    """
    def __init__(self):
        pass

    def generate_trace(self, 
                       input_keys: List[str], 
                       activated_rules: List[str], 
                       result_status: str) -> TraceModel:
        """
        Creates a sequential trace of how the decision was reached.
        """
        decision_chain = []
        
        # 1. Inputs
        for key in input_keys:
            decision_chain.append(f"INPUT_{key.upper()}")
        
        # 2. Rule Triggers
        for rule_id in activated_rules:
            decision_chain.append(f"RULE_{rule_id}_TRIGGER")
            
        # 3. Final Decision
        decision_chain.append(f"FINAL_{result_status.upper()}_DECISION")

        return TraceModel(
            trace_id=str(uuid.uuid4()),
            decision_chain=decision_chain,
            traversed_rules=activated_rules,
            traversed_nodes=[], # To be filled by dependency engine if needed
            metadata={"status": result_status}
        )
