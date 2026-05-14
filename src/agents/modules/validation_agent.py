from typing import Any, Dict
from src.agents.base_agent import BaseAgent
from src.core.orchestrator.orchestrator import Orchestrator

class ValidationAgent(BaseAgent):
    """
    Executes the validation flow by communicating with the core orchestrator/engine.
    """
    def __init__(self, core_orchestrator: Orchestrator):
        self.orchestrator = core_orchestrator

    def execute(self, payload: Dict[str, Any]) -> Any:
        query = payload.get("query")
        session_id = payload.get("session_id", "default")
        include_explanation = payload.get("include_explanation", True)
        
        # Delegates to the core orchestrator which manages the rule engine flow
        return self.orchestrator.process_query(
            query=query, 
            session_id=session_id, 
            include_explanation=include_explanation
        )
