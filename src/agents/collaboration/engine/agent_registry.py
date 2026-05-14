from typing import Dict, List, Any, Optional
from src.agents.registry import agent_registry as global_registry

class AgentRegistry:
    """
    Collaboration-specific agent metadata registry.
    Extends global registry functionality with collaboration metadata.
    """
    def __init__(self):
        self._metadata: Dict[str, Dict[str, Any]] = {}

    def register_metadata(self, agent_id: str, domain: str, capabilities: List[str], 
                          dependencies: List[str] = None, priority: int = 1):
        self._metadata[agent_id] = {
            "domain": domain,
            "capabilities": capabilities,
            "dependencies": dependencies or [],
            "priority": priority
        }

    def get_metadata(self, agent_id: str) -> Optional[Dict[str, Any]]:
        return self._metadata.get(agent_id)

    def list_agents_by_capability(self, capability: str) -> List[str]:
        return [
            agent_id for agent_id, meta in self._metadata.items()
            if capability in meta["capabilities"]
        ]

    def list_agents_by_domain(self, domain: str) -> List[str]:
        return [
            agent_id for agent_id, meta in self._metadata.items()
            if meta["domain"] == domain
        ]
        
    def list_all_agent_ids(self) -> List[str]:
        return list(self._metadata.keys())
