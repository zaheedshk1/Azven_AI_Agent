import uuid
from typing import List, Optional
from ..models.correction_models import FailureEvent, FailureType, CorrectionPlan, CorrectionAction

class CorrectionPlanner:
    """
    Generates deterministic correction plans based on failure root causes.
    """
    def plan_correction(self, failure: FailureEvent) -> CorrectionPlan:
        steps = []
        
        if failure.failure_type == FailureType.DATA_MISSING:
            steps.append(CorrectionAction(
                action_id=f"ACT_{uuid.uuid4().hex[:8]}",
                action_type="REFRESH_DATA",
                target_component=failure.source_component,
                payload={"missing_data": failure.metadata.get("missing_data")}
            ))
            steps.append(CorrectionAction(
                action_id=f"ACT_{uuid.uuid4().hex[:8]}",
                action_type="RETRY_OPERATION",
                target_component=failure.source_component
            ))
            impact = "Low: Refreshing input data and retrying."
            
        elif failure.failure_type == FailureType.DEPENDENCY_ERROR:
            steps.append(CorrectionAction(
                action_id=f"ACT_{uuid.uuid4().hex[:8]}",
                action_type="REBUILD_DEPENDENCY_GRAPH",
                target_component="PlanningEngine"
            ))
            steps.append(CorrectionAction(
                action_id=f"ACT_{uuid.uuid4().hex[:8]}",
                action_type="RESTART_WORKFLOW",
                target_component=failure.source_component
            ))
            impact = "Medium: Rebuilding workflow graph to resolve dependency conflicts."
            
        elif failure.failure_type == FailureType.AGENT_CRASH:
            steps.append(CorrectionAction(
                action_id=f"ACT_{uuid.uuid4().hex[:8]}",
                action_type="REINITIALIZE_AGENT",
                target_component=failure.source_component
            ))
            steps.append(CorrectionAction(
                action_id=f"ACT_{uuid.uuid4().hex[:8]}",
                action_type="RETRY_TASK",
                target_component=failure.source_component
            ))
            impact = "High: Restarting crashed agent and re-executing task."
            
        else:
            steps.append(CorrectionAction(
                action_id=f"ACT_{uuid.uuid4().hex[:8]}",
                action_type="LOG_AND_ESCALATE",
                target_component="EscalationEngine"
            ))
            impact = "Critical: Unrecognized failure, escalation required."

        return CorrectionPlan(
            plan_id=f"PLAN_{uuid.uuid4().hex[:8]}",
            failure_id=failure.failure_id,
            steps=steps,
            estimated_impact=impact
        )
