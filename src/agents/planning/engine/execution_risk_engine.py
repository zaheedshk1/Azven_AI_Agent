from typing import List
from ..models.planning_models import WorkflowPlan, ExecutionRisk

class ExecutionRiskEngine:
    """
    Detects potential risks in the scheduled execution plan.
    """
    def analyze_risks(self, plan: WorkflowPlan) -> List[ExecutionRisk]:
        risks = []
        
        # 1. Bottleneck detection (too many tasks in one step)
        for step in plan.steps:
            if len(step.tasks) > 5:
                risks.append(ExecutionRisk(
                    risk_id="BOTTLENECK_STEP",
                    severity="MEDIUM",
                    description=f"Step {step.step_number} has {len(step.tasks)} parallel tasks, potential resource contention.",
                    mitigation="Consider sequencing non-competing tasks."
                ))
                
        # 2. Critical path detection
        if plan.total_steps > 10:
             risks.append(ExecutionRisk(
                    risk_id="DEEP_DEPENDENCY_CHAIN",
                    severity="HIGH",
                    description="The workflow has a very deep dependency chain.",
                    mitigation="Review task granularity and combine non-dependent components."
                ))
                
        return risks
