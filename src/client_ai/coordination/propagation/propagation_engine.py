from typing import Dict, Any, List, Optional
import uuid
from src.client_ai.coordination.models.coordination_models import CoordinationTrace, CoordinationTraceType
from src.client_ai.coordination.traces.trace_manager import trace_manager

class RequirementPropagationEngine:
    """
    Propagates client requirement changes to all downstream agents and systems.
    Maintains a dependency graph of system impacts.
    """
    def __init__(self):
        # Maps client signal changes to the agents that need to be notified
        self.dependency_graph = {
            "budget": ["BOQ", "Interior", "Recommendation", "Finance"],
            "privacy_preference": ["Spatial", "Architectural", "Interior", "Recommendation"],
            "lifestyle": ["Spatial", "Architectural", "Interior", "Recommendation"],
            "emotional_goals": ["Interior", "Lighting", "Recommendation"],
            "family_structure": ["Spatial", "Architectural", "Accessibility", "Recommendation"],
            "material_preferences": ["Interior", "BOQ", "Recommendation"]
        }

    def propagate_change(self, session_id: str, change_type: str, new_value: Any) -> Dict[str, Any]:
        """
        Calculates the impact of a requirement change and identifies target agents for notification.
        """
        impacted_agents = self.dependency_graph.get(change_type, ["Recommendation"])
        
        logic_chain = [
            f"Detected change in '{change_type}' to '{new_value}'.",
            f"Identified {len(impacted_agents)} impacted agents: {', '.join(impacted_agents)}.",
            f"Triggering downstream recalculation for {change_type} dependencies."
        ]
        
        trace = trace_manager.create_trace(
            session_id=session_id,
            trace_type=CoordinationTraceType.PROPAGATION,
            description=f"Propagating {change_type} update",
            involved_agents=impacted_agents,
            impacted_components=[change_type],
            logic_chain=logic_chain
        )
        
        return {
            "change_type": change_type,
            "new_value": new_value,
            "impacted_agents": impacted_agents,
            "trace_id": trace.id
        }

    def get_initial_propagation(self, session_id: str, reasoning_data: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Propagates all initial profile findings to the ecosystem.
        """
        propagations = []
        # Propagate high-level summaries and constraints
        if "lifestyle_summary" in reasoning_data:
            propagations.append(self.propagate_change(session_id, "lifestyle", reasoning_data["lifestyle_summary"]))
        
        if "budget_constraints" in reasoning_data:
            propagations.append(self.propagate_change(session_id, "budget", reasoning_data["budget_constraints"]))

        if "emotional_intent_summary" in reasoning_data:
            propagations.append(self.propagate_change(session_id, "emotional_goals", reasoning_data["emotional_intent_summary"]))
            
        return propagations
