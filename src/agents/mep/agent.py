from typing import Any, Dict
from src.agents.base_agent import BaseAgent
from .engine.mep_orchestrator import MEPOrchestrator

class MEPAgent(BaseAgent):
    """
    Agent responsible for MEP Coordination reasoning.
    """
    def __init__(self):
        self.domain = "mep"
        self.orchestrator = MEPOrchestrator()

    def execute(self, payload: Dict[str, Any]) -> Any:
        action = payload.get("action", "analyze")
        data = payload.get("data", {})

        if action == "analyze":
            return self.orchestrator.analyze_coordination(data).dict()
        elif action == "hvac":
            return self.orchestrator.hvac.analyze(data).dict()
        elif action == "plumbing":
            return self.orchestrator.plumbing.analyze(data).dict()
        elif action == "electrical":
            return self.orchestrator.electrical.analyze(data).dict()
        elif action == "clashes":
            return {"clashes": [c.dict() for c in self.orchestrator.clash.analyze(data)]}
        else:
            return {"error": f"Unknown action: {action}"}
