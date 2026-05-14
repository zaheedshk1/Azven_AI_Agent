from typing import Dict, Any, List
import uuid
from src.client_ai.coordination.models.coordination_models import AgentConflict, CoordinationTraceType
from src.client_ai.coordination.traces.trace_manager import trace_manager

class ClientAgentConflictResolver:
    """
    Resolves inter-agent conflicts using priority-aware negotiation and client-priority overrides.
    """
    def __init__(self):
        self.conflicts: Dict[str, List[AgentConflict]] = {}

    def resolve_conflicts(self, session_id: str, reasoning: Any) -> List[AgentConflict]:
        """
        Detects and attempts to resolve conflicts between different agent goals.
        """
        detected = self._detect_conflicts(reasoning)
        resolved = []
        
        for conflict in detected:
            self._apply_resolution_strategy(conflict, reasoning)
            resolved.append(conflict)
            
        self.conflicts[session_id] = resolved
        
        if resolved:
            trace_manager.create_trace(
                session_id=session_id,
                trace_type=CoordinationTraceType.CONFLICT,
                description=f"Resolved {len(resolved)} multi-agent conflicts",
                involved_agents=list(set([a for c in resolved for a in c.agents])),
                impacted_components=[c.conflict_type for c in resolved],
                logic_chain=[f"Resolved {c.conflict_type} using {c.resolution_strategy}" for c in resolved]
            )
            
        return resolved

    def _detect_conflicts(self, reasoning: Any) -> List[AgentConflict]:
        conflicts = []
        priority_map = reasoning.priority_map
        
        # 1. Budget vs Luxury
        if priority_map.get("luxury", 0) > 0.8 and reasoning.budget_constraints["tier"] == "ECONOMY":
            conflicts.append(AgentConflict(
                id=f"CONF_{uuid.uuid4().hex[:4]}",
                agents=["Finance", "Interior", "Recommendation"],
                conflict_type="BUDGET_VS_LUXURY",
                description="High luxury expectations in an Economy budget tier.",
                severity="HIGH",
                resolution_strategy="PENDING"
            ))
            
        # 2. Openness vs Privacy
        if priority_map.get("privacy", 0) > 0.8 and "OPEN_LAYOUT" in reasoning.circulation_expectations:
            conflicts.append(AgentConflict(
                id=f"CONF_{uuid.uuid4().hex[:4]}",
                agents=["Spatial", "Architectural", "Interior"],
                conflict_type="OPENNESS_VS_PRIVACY",
                description="High privacy need conflicting with requested open layout.",
                severity="MEDIUM",
                resolution_strategy="PENDING"
            ))
            
        return conflicts

    def _apply_resolution_strategy(self, conflict: AgentConflict, reasoning: Any):
        if conflict.conflict_type == "BUDGET_VS_LUXURY":
            conflict.resolution_strategy = "Weighted toward Budget. Suggest premium 'focal points' while maintaining economy base."
            conflict.is_resolved = True
        elif conflict.conflict_type == "OPENNESS_VS_PRIVACY":
            conflict.resolution_strategy = "Hybrid solution: Use switchable glass or strategic partition buffers."
            conflict.is_resolved = True
        else:
            conflict.resolution_strategy = "Manual review required."
