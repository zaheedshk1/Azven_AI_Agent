from typing import List, Dict, Any
from src.agents.planning.engine.autonomous_planner import AutonomousPlanner
from src.agents.planning.models.planning_models import PlanningTask

class AutonomousPlanningEngine:
    """
    Orchestrates the autonomous task planning for architectural workflows.
    """
    def __init__(self):
        self.planner = AutonomousPlanner()

    def create_execution_plan(self, intent: str, context: Dict[str, Any]) -> Dict[str, Any]:
        # Map intent to tasks
        tasks = [
            PlanningTask(task_id="P1", agent_type="GEOMETRY", description="Parse BIM model"),
            PlanningTask(task_id="P2", agent_type="SEMANTIC", description="Generate semantic map"),
            PlanningTask(task_id="P3", agent_type="COMPLIANCE", description="Validate NBC rules"),
            PlanningTask(task_id="P4", agent_type="COST", description="Estimate project cost")
        ]
        
        dependencies = {
            "P2": ["P1"],
            "P3": ["P2"],
            "P4": ["P3"]
        }
        
        return self.planner.generate_plan(tasks, dependencies)
