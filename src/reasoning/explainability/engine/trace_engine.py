import uuid
from typing import List, Dict, Any
from src.reasoning.explainability.models.trace_model import TraceModel

class TraceEngine:
    """
    Tracks the decision path from input to final recommendation/validation.
    """
    
    def create_trace(self, 
                    inputs: Dict[str, Any], 
                    rules_activated: List[str], 
                    nodes_traversed: List[str],
                    final_decision: str) -> TraceModel:
        """
        Generates a traceable decision chain.
        """
        chain = ["START"]
        
        # Add inputs to chain
        for key in inputs.keys():
            chain.append(f"INPUT_{key.upper()}")
            
        # Add rule triggers
        for rule in rules_activated:
            chain.append(f"RULE_TRIGGERED_{rule}")
            
        # Add knowledge graph nodes
        for node in nodes_traversed:
            chain.append(f"KNOWLEDGE_NODE_{node}")
            
        chain.append(f"FINAL_DECISION_{final_decision}")
        
        return TraceModel(
            trace_id=str(uuid.uuid4()),
            decision_chain=chain,
            traversed_rules=rules_activated,
            traversed_nodes=nodes_traversed,
            metadata={"inputs": list(inputs.keys())}
        )
