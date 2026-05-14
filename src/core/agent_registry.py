from typing import Dict, List, Type
from src.core.agent_interface import BaseAgent

class AgentRegistry:
    def __init__(self):
        self._agents: Dict[str, BaseAgent] = {}

    def register(self, domain: str, agent: BaseAgent):
        """Registers an agent for a specific domain."""
        self._agents[domain] = agent

    def get_agent(self, domain: str) -> BaseAgent:
        """Retrieves the agent for a given domain."""
        return self._agents.get(domain)

    def list_domains(self) -> List[str]:
        """Lists all registered domains."""
        return list(self._agents.keys())

# Global registry instance
registry = AgentRegistry()
