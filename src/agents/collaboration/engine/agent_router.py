from typing import List, Dict, Any
from .agent_registry import AgentRegistry

class AgentRouter:
    """
    Automatically routes tasks to the correct agents based on capabilities.
    """
    def __init__(self, registry: AgentRegistry):
        self.registry = registry

    def route_request(self, intent: str) -> List[str]:
        """
        Maps a natural language-like intent or task type to a list of agent IDs.
        """
        intent_upper = intent.upper()
        target_agents = []

        if "COST" in intent_upper:
            target_agents.extend(self.registry.list_agents_by_capability("COST_ESTIMATION"))
        if "SAFETY" in intent_upper or "COMPLIANCE" in intent_upper:
            target_agents.extend(self.registry.list_agents_by_capability("CODE_VALIDATION"))
        if "MEP" in intent_upper:
            target_agents.extend(self.registry.list_agents_by_capability("MEP_ANALYSIS"))
        if "SPATIAL" in intent_upper or "LAYOUT" in intent_upper:
            target_agents.extend(self.registry.list_agents_by_capability("SPATIAL_REASONING"))
        if "BIM" in intent_upper or "RISK" in intent_upper:
            target_agents.extend(self.registry.list_agents_by_capability("BIM_COGNITION"))

        # Remove duplicates while preserving order
        return list(dict.fromkeys(target_agents))
