import uuid
from typing import List, Dict, Any
from ..models.planning_models import PlanningTrace, PlanningDecision, ExecutionRisk

class ExecutionTraceManager:
    """
    Manages and stores traces of the planning process.
    """
    def __init__(self):
        self.traces: Dict[str, PlanningTrace] = {}

    def create_trace(self, plan_id: str, 
                     decisions: List[PlanningDecision],
                     risks: List[ExecutionRisk],
                     order: List[str],
                     graph: Dict[str, List[str]]) -> str:
        trace_id = str(uuid.uuid4())
        trace = PlanningTrace(
            trace_id=trace_id,
            plan_id=plan_id,
            decisions=decisions,
            risks_detected=risks,
            execution_order=order,
            dependency_graph=graph
        )
        self.traces[trace_id] = trace
        return trace_id

    def get_trace(self, trace_id: str) -> PlanningTrace:
        return self.traces.get(trace_id)
