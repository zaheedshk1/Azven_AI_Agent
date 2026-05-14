from typing import Dict, Any
from ..models.planning_models import WorkflowPlan

class PlanningMemoryEngine:
    """
    Persists and retrieves planning artifacts.
    """
    def __init__(self):
        self.plans: Dict[str, WorkflowPlan] = {}

    def store_plan(self, plan: WorkflowPlan):
        self.plans[plan.plan_id] = plan

    def get_plan(self, plan_id: str) -> WorkflowPlan:
        return self.plans.get(plan_id)

    def list_plans(self) -> Dict[str, WorkflowPlan]:
        return self.plans
