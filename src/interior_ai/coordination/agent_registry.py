from typing import Dict, List, Any, Optional
from src.interior_ai.coordination.coordination_models import AgentMetadata, AgentCapability, AgentPriority

class InteriorAgentRegistry:
    """
    Dynamic registry for all participating agents in the interior coordination ecosystem.
    """
    def __init__(self):
        self._agents: Dict[str, Any] = {}
        self._metadata: Dict[str, AgentMetadata] = {}

    def register(self, agent_id: str, agent: Any, metadata: AgentMetadata):
        """
        Registers an agent with its coordination metadata.
        """
        self._agents[agent_id] = agent
        self._metadata[agent_id] = metadata

    def get_agent(self, agent_id: str) -> Optional[Any]:
        """Retrieves an agent by ID."""
        return self._agents.get(agent_id)

    def get_metadata(self, agent_id: str) -> Optional[AgentMetadata]:
        """Retrieves agent metadata by ID."""
        return self._metadata.get(agent_id)

    def list_agents(self) -> List[str]:
        """Lists all registered agent IDs."""
        return list(self._agents.keys())

    def get_agents_by_capability(self, capability: AgentCapability) -> List[str]:
        """Returns agent IDs that support a specific capability."""
        return [
            agent_id for agent_id, meta in self._metadata.items()
            if capability in meta.capabilities
        ]

    def get_priority_order(self) -> List[str]:
        """Returns agent IDs sorted by priority (CRITICAL -> LOW)."""
        priority_map = {
            AgentPriority.CRITICAL: 0,
            AgentPriority.HIGH: 1,
            AgentPriority.MEDIUM: 2,
            AgentPriority.LOW: 3
        }
        return sorted(
            self._agents.keys(),
            key=lambda x: priority_map[self._metadata[x].priority]
        )

# Global singleton registry
interior_agent_registry = InteriorAgentRegistry()
