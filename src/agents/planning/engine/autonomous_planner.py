from typing import List, Dict, Any
from .task_dependency_graph import TaskDependencyGraph
from .dependency_resolver import DependencyResolver
from .parallel_execution_engine import ParallelExecutionEngine
from .execution_priority_engine import ExecutionPriorityEngine
from .workflow_scheduler import WorkflowScheduler
from .workflow_validator import WorkflowValidator
from .execution_risk_engine import ExecutionRiskEngine
from .execution_trace_manager import ExecutionTraceManager
from ..models.planning_models import PlanningTask, WorkflowPlan, PlanningDecision

class AutonomousPlanner:
    """
    Core planning engine for deterministic agent execution sequencing.
    """
    def __init__(self):
        self.priority_engine = ExecutionPriorityEngine()
        self.trace_manager = ExecutionTraceManager()

    def generate_plan(self, tasks: List[PlanningTask], dependencies: Dict[str, List[str]]) -> Dict[str, Any]:
        # 1. Build Graph
        graph = TaskDependencyGraph()
        for task in tasks:
            graph.add_task(task, dependencies.get(task.task_id, []))
            
        # 2. Validate
        validator = WorkflowValidator(graph)
        validation_results = validator.validate()
        if not validation_results["is_valid"]:
            return {"error": validation_results["errors"], "is_valid": False}

        # 3. Engines
        resolver = DependencyResolver(graph)
        parallel_engine = ParallelExecutionEngine(graph)
        scheduler = WorkflowScheduler(graph, parallel_engine, self.priority_engine)
        risk_engine = ExecutionRiskEngine()

        # 4. Process
        execution_order = resolver.resolve_execution_order()
        plan = scheduler.schedule_workflow()
        risks = risk_engine.analyze_risks(plan)
        
        # 5. Decisions Trace
        decisions = [
            PlanningDecision(decision_id="D1", reasoning="Topological sort used for ordering", outcome="Linear order established"),
            PlanningDecision(decision_id="D2", reasoning="Parallel grouping based on graph depth", outcome="Optimized step sequence")
        ]
        
        trace_id = self.trace_manager.create_trace(
            plan.plan_id,
            decisions,
            risks,
            execution_order,
            graph.get_graph()
        )

        return {
            "is_valid": True,
            "plan": plan.model_dump(),
            "execution_order": execution_order,
            "risks": [r.model_dump() for r in risks],
            "trace_id": trace_id
        }
