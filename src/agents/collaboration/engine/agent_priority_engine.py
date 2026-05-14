from typing import List, Dict, Any
from .agent_registry import AgentRegistry

class AgentPriorityEngine:
    """
    Manages agent priority levels for task scheduling and conflict resolution.
    """
    def __init__(self, registry: AgentRegistry):
        self.registry = registry

    def get_highest_priority_agent(self, agent_ids: List[str]) -> str:
        if not agent_ids:
            return ""
            
        priorities = []
        for aid in agent_ids:
            meta = self.registry.get_metadata(aid)
            priority = meta.get("priority", 1) if meta else 1
            priorities.append((aid, priority))
            
        # Sort by priority (higher value = higher priority)
        priorities.sort(key=lambda x: x[1], reverse=True)
        return priorities[0][0]

    def rank_agents(self, agent_ids: List[str]) -> List[str]:
        priorities = []
        for aid in agent_ids:
            meta = self.registry.get_metadata(aid)
            priority = meta.get("priority", 1) if meta else 1
            priorities.append((aid, priority))
        
        priorities.sort(key=lambda x: x[1], reverse=True)
        return [p[0] for p in priorities]
