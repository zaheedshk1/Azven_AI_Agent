from typing import List, Dict, Any
from .autonomous_planner import AutonomousPlanner
from ..models.planning_models import PlanningTask

class PlanningOrchestrator:
    """
    Orchestrates the planning process for API consumption.
    """
    def __init__(self):
        self.planner = AutonomousPlanner()

    def create_plan(self, task_data: List[Dict[str, Any]], dependencies: Dict[str, List[str]]) -> Dict[str, Any]:
        tasks = [PlanningTask(**t) for t in task_data]
        return self.planner.generate_plan(tasks, dependencies)

    def get_status(self) -> Dict[str, Any]:
        return {
            "status": "Autonomous Planning Engine Active",
            "capabilities": [
                "Dependency Resolution",
                "Parallel Workflow Scheduling",
                "Priority Escalation",
                "Execution Risk Analysis",
                "Workflow Validation"
            ],
            "version": "1.0.0"
        }

    def get_trace(self, trace_id: str) -> Dict[str, Any]:
        trace = self.planner.trace_manager.get_trace(trace_id)
        return trace.model_dump() if trace else {"error": "Trace not found"}
