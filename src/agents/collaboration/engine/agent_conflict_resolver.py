from typing import List, Dict, Any, Optional
from .agent_priority_engine import AgentPriorityEngine
from ..models.collaboration_models import AgentConflict

class AgentConflictResolver:
    """
    Resolves contradictory agent outputs deterministically using priority logic.
    """
    def __init__(self, priority_engine: AgentPriorityEngine):
        self.priority_engine = priority_engine

    def resolve_conflicts(self, outputs: Dict[str, Any]) -> Dict[str, Any]:
        """
        Detects and resolves conflicts in agent outputs.
        For simplicity, if multiple agents provide the same key with different values,
        the highest priority agent wins.
        """
        resolved_output = {}
        conflicts = []
        
        # Track which agent provided which value for each key
        key_providers: Dict[str, Dict[str, Any]] = {}
        
        for agent_id, output in outputs.items():
            if not isinstance(output, dict): continue
            
            for key, value in output.items():
                if key not in key_providers:
                    key_providers[key] = {}
                key_providers[key][agent_id] = value

        for key, providers in key_providers.items():
            if len(providers) == 1:
                resolved_output[key] = list(providers.values())[0]
            else:
                # Conflict detected
                agent_ids = list(providers.keys())
                winner = self.priority_engine.get_highest_priority_agent(agent_ids)
                resolved_output[key] = providers[winner]
                
                conflicts.append(AgentConflict(
                    conflict_id=f"conflict_{key}",
                    involved_agents=agent_ids,
                    description=f"Contradictory values for key '{key}'",
                    resolution=f"Prioritized agent '{winner}'"
                ))
        
        return {
            "resolved_data": resolved_output,
            "conflicts": [c.model_dump() for c in conflicts]
        }
