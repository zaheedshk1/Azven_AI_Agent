from typing import Dict, Any, Type
from src.agents.base_agent import BaseAgent

class AgentRegistry:
    """
    Central registry for multi-agent system components.
    """
    def __init__(self):
        self._agents: Dict[str, BaseAgent] = {}

    def register(self, agent_id: str, agent: BaseAgent):
        """Registers a new agent."""
        self._agents[agent_id] = agent

    def get_agent(self, agent_id: str) -> BaseAgent:
        """Retrieves an agent by its ID."""
        return self._agents.get(agent_id)

    def list_agents(self):
        """Lists all registered agents."""
        return list(self._agents.keys())

# Global singleton registry for the new architecture
agent_registry = AgentRegistry()
