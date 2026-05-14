from typing import Dict
from ..models.planning_models import WorkflowState

class WorkflowStateManager:
    """
    Tracks the execution state of active workflows.
    """
    def __init__(self):
        self.states: Dict[str, WorkflowState] = {}

    def initialize_state(self, workflow_id: str):
        self.states[workflow_id] = WorkflowState(workflow_id=workflow_id)

    def update_status(self, workflow_id: str, status: str):
        if workflow_id in self.states:
            self.states[workflow_id].status = status

    def complete_task(self, workflow_id: str, task_id: str):
        if workflow_id in self.states:
            self.states[workflow_id].completed_tasks.append(task_id)

    def fail_task(self, workflow_id: str, task_id: str):
        if workflow_id in self.states:
            self.states[workflow_id].failed_tasks.append(task_id)

    def get_state(self, workflow_id: str) -> WorkflowState:
        return self.states.get(workflow_id)
