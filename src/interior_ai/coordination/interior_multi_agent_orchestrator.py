from typing import List, Dict, Any, Optional
from src.interior_ai.coordination.coordination_engine import coordination_engine
from src.interior_ai.coordination.agent_registry import interior_agent_registry

class InteriorMultiAgentOrchestrator:
    """
    Unified multi-agent interior intelligence orchestrator.
    Connects all AI agents into one collaborative ecosystem.
    Delegates high-level coordination to the CoordinationEngine.
    """
    def __init__(self):
        self.engine = coordination_engine

    def analyze_design(self, session_id: str, design_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Orchestrates a multi-agent design analysis using the coordination engine.
        """
        return self.engine.coordinate(session_id, design_data)

    def get_agent_status(self) -> List[Dict[str, Any]]:
        """
        Returns the status and priority of all registered agents.
        """
        agents = []
        for agent_id in interior_agent_registry.list_agents():
            meta = interior_agent_registry.get_metadata(agent_id)
            agents.append({
                "id": agent_id,
                "status": "Ready",
                "priority": meta.priority if meta else "MEDIUM"
            })
        return agents

# Global singleton orchestrator
interior_multi_agent_orchestrator = InteriorMultiAgentOrchestrator()
