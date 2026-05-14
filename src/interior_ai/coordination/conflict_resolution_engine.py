from typing import List, Dict, Any, Optional
from src.interior_ai.coordination.coordination_models import CoordinationConflict, AgentPriority

class ConflictResolutionEngine:
    """
    Deterministic conflict management for multi-agent coordination.
    """
    def __init__(self):
        self._conflicts: List[CoordinationConflict] = []

    def detect_conflicts(self, agent_data: Dict[str, Any]) -> List[CoordinationConflict]:
        """
        Detects conflicts based on agent outputs and domain rules.
        """
        conflicts = []
        
        # Example conflict logic (placeholder for real domain rules)
        # 1. Compliance vs Luxury (Compliance wins)
        if "compliance" in agent_data and "interior" in agent_data:
            if self._has_clearance_violation(agent_data):
                conflicts.append(CoordinationConflict(
                    conflict_id="CF_001",
                    agents_involved=["ComplianceAI", "InteriorAI"],
                    description="Luxury layout conflicts with NBC circulation clearances.",
                    severity=AgentPriority.CRITICAL,
                    resolution_strategy="PRIORITIZE_COMPLIANCE",
                    suggested_alternative="Reduce furniture size or move by 300mm."
                ))

        # 2. Budget vs Luxury (Budget wins if HIGH severity)
        if "boq" in agent_data and "interior" in agent_data:
            if self._is_over_budget(agent_data):
                conflicts.append(CoordinationConflict(
                    conflict_id="CF_002",
                    agents_involved=["BOQAI", "InteriorAI"],
                    description="Furniture selection exceeds target budget thresholds.",
                    severity=AgentPriority.HIGH,
                    resolution_strategy="REDUCE_SPECIFICATION",
                    suggested_alternative="Switch to premium veneer from solid wood."
                ))

        self._conflicts.extend(conflicts)
        return conflicts

    def _has_clearance_violation(self, data: Dict[str, Any]) -> bool:
        # Mock logic: checking for 'violation' in compliance results
        return data.get("compliance", {}).get("status") == "FAIL"

    def _is_over_budget(self, data: Dict[str, Any]) -> bool:
        # Mock logic: checking if total cost > target
        return data.get("boq", {}).get("total_cost", 0) > data.get("boq", {}).get("target_budget", 1000000)

    def resolve_conflicts(self) -> List[Dict[str, Any]]:
        """
        Resolves conflicts using deterministic priority rules.
        """
        resolutions = []
        for conflict in self._conflicts:
            resolution = {
                "conflict_id": conflict.conflict_id,
                "resolved_by": conflict.resolution_strategy,
                "action": f"Apply {conflict.resolution_strategy} logic",
                "alternative": conflict.suggested_alternative
            }
            resolutions.append(resolution)
        return resolutions
