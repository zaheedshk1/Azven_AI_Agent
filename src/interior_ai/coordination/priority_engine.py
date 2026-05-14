from typing import List, Dict, Any
from src.interior_ai.coordination.coordination_models import AgentPriority

class PriorityEngine:
    """
    Deterministic priority logic for multi-agent events and resolutions.
    """
    def resolve_priority(self, event_type: str, agent_id: str) -> AgentPriority:
        """
        Determines the priority of an event based on type and source agent.
        """
        # CRITICAL: compliance violations, accessibility failures
        if event_type in ["COMPLIANCE_VIOLATION", "ACCESSIBILITY_FAILURE"]:
            return AgentPriority.CRITICAL
        
        # HIGH: circulation issues, collision issues
        if event_type in ["CIRCULATION_ISSUE", "GEOMETRY_COLLISION"]:
            return AgentPriority.HIGH
        
        # MEDIUM: luxury improvements, visual enhancements
        if event_type in ["LUXURY_IMPROVEMENT", "VISUAL_ENHANCEMENT"]:
            return AgentPriority.MEDIUM
        
        # LOW: aesthetic refinements
        return AgentPriority.LOW

    def get_sorted_events(self, events: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """
        Sorts a list of events by their resolved priority.
        """
        priority_map = {
            AgentPriority.CRITICAL: 0,
            AgentPriority.HIGH: 1,
            AgentPriority.MEDIUM: 2,
            AgentPriority.LOW: 3
        }
        
        return sorted(
            events,
            key=lambda x: priority_map[self.resolve_priority(x.get("type"), x.get("agent_id"))]
        )
