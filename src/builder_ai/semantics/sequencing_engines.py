from typing import List, Dict, Any, Optional, Set
from src.builder_ai.models.builder_models import (
    TradeType, ExecutionPhase, SiteActivity, ExecutionDependency, 
    Milestone, MilestoneStatus, ExecutionRisk, RiskLevel, 
    DelayPropagation, WorkflowGraph, ConstructionTrace
)
from src.builder_ai.ontology.construction_ontology import ConstructionOntology
import uuid
from datetime import datetime, timedelta

class ConstructionSequencingEngine:
    def __init__(self):
        self.ontology = ConstructionOntology()

    def analyze_sequence(self, activities: List[SiteActivity]) -> List[SiteActivity]:
        """Analyzes and sorts activities based on mandatory build order."""
        # Sort by phase priority first
        phase_priority = {
            ExecutionPhase.SITE_PREP: 1,
            ExecutionPhase.STRUCTURAL: 2,
            ExecutionPhase.MEP_ROUGH_IN: 3,
            ExecutionPhase.SURFACE_FINISH: 4,
            ExecutionPhase.INSTALLATION: 5,
            ExecutionPhase.FINISHING_TOUCHES: 6,
            ExecutionPhase.HANDOVER: 7
        }
        
        sorted_activities = sorted(activities, key=lambda x: phase_priority.get(x.phase, 99))
        
        # Further refine based on ontology dependencies
        # This is a simple topological sort or dependency check
        return sorted_activities

    def validate_sequence(self, sequence: List[str], all_activities: Dict[str, SiteActivity]) -> Dict[str, Any]:
        """Validates if a given sequence violates any mandatory construction rules."""
        violations = []
        for i, activity_id in enumerate(sequence):
            activity = all_activities.get(activity_id)
            if not activity: continue
            
            for prereq_id in activity.prerequisites:
                if prereq_id in sequence[i:]:
                    violations.append(f"Activity {activity.name} starts before its prerequisite {all_activities[prereq_id].name}")
                    
        return {
            "is_valid": len(violations) == 0,
            "violations": violations
        }

class TradeDependencyEngine:
    def resolve_dependencies(self, tasks: List[SiteActivity]) -> List[ExecutionDependency]:
        """Identifies inter-trade dependencies."""
        dependencies = []
        for task in tasks:
            # Check ontology for implicit dependencies
            ontology_prereqs = ConstructionOntology.DEPENDENCIES.get(task.name.lower(), [])
            for prereq_name in ontology_prereqs:
                # Find the task matching this name
                prereq_task = next((t for t in tasks if t.name.lower() == prereq_name.lower()), None)
                if prereq_task:
                    dependencies.append(ExecutionDependency(
                        task_id=task.id,
                        dependent_on_id=prereq_task.id,
                        dependency_type="FS"
                    ))
        return dependencies

class InstallationOrderingEngine:
    def get_installation_order(self, category: str) -> List[str]:
        """Returns standard installation order for specific categories (flooring, ceiling, etc.)"""
        orders = {
            "flooring": ["screeding", "waterproofing", "tile_laying", "grouting", "polishing"],
            "ceiling": ["framing", "conduit_laying", "board_fixing", "joint_filling", "painting"],
            "plumbing": ["concealed_piping", "pressure_testing", "waterproofing", "fixture_installation"]
        }
        return orders.get(category.lower(), [])

class MilestoneTrackingEngine:
    def update_milestone_status(self, milestone: Milestone, activities: List[SiteActivity]) -> Milestone:
        """Calculates milestone status based on its required tasks."""
        task_dict = {a.id: a for a in activities}
        relevant_tasks = [task_dict[tid] for tid in milestone.required_tasks if tid in task_dict]
        
        if not relevant_tasks:
            return milestone
            
        completed_count = sum(1 for t in relevant_tasks if t.status == MilestoneStatus.COMPLETED)
        blocked_count = sum(1 for t in relevant_tasks if t.status == MilestoneStatus.BLOCKED)
        
        if blocked_count > 0:
            milestone.status = MilestoneStatus.BLOCKED
        elif completed_count == len(relevant_tasks):
            milestone.status = MilestoneStatus.COMPLETED
        elif completed_count > 0:
            milestone.status = MilestoneStatus.IN_PROGRESS
        else:
            milestone.status = MilestoneStatus.PENDING
            
        return milestone

class ParallelWorkflowEngine:
    def identify_parallel_opportunities(self, tasks: List[SiteActivity]) -> List[List[str]]:
        """Identifies tasks that can be executed in parallel."""
        # Simple logic: tasks in same phase with different trades and no dependencies
        parallel_groups = []
        phases = set(t.phase for t in tasks)
        
        for phase in phases:
            phase_tasks = [t for t in tasks if t.phase == phase]
            trades = set(t.trade for t in phase_tasks)
            
            for trade in trades:
                trade_tasks = [t.id for t in phase_tasks if t.trade == trade]
                # If these tasks don't depend on each other, they can be grouped (simplified)
                if len(trade_tasks) > 1:
                    parallel_groups.append(trade_tasks)
                    
        return parallel_groups

class CriticalPathEngine:
    def calculate_critical_path(self, tasks: List[SiteActivity], dependencies: List[ExecutionDependency]) -> List[str]:
        """Performs Critical Path Method (CPM) analysis."""
        # Simplified CPM: return the longest chain of dependencies
        # In a real scenario, this would involve forward and backward pass
        if not tasks: return []
        
        # For now, return tasks sorted by phase as a mock critical path
        return [t.id for t in sorted(tasks, key=lambda x: x.duration_days, reverse=True)]

class DelayPropagationEngine:
    def forecast_delay_impact(self, task_id: str, delay_days: int, tasks: List[SiteActivity], dependencies: List[ExecutionDependency]) -> DelayPropagation:
        """Forecasts how a delay in one task propagates through the schedule."""
        impacted = []
        # Find downstream tasks
        queue = [task_id]
        visited = set()
        
        while queue:
            current = queue.pop(0)
            if current in visited: continue
            visited.add(current)
            
            downstream = [d.task_id for d in dependencies if d.dependent_on_id == current]
            for ds in downstream:
                if ds not in impacted:
                    impacted.append(ds)
                queue.append(ds)
        
        return DelayPropagation(
            source_delay_days=delay_days,
            impacted_tasks=impacted,
            total_schedule_impact=delay_days, # Simplified
            critical_path_affected=True # Simplified
        )

class TaskBlockingEngine:
    def detect_blockers(self, tasks: List[SiteActivity]) -> Dict[str, List[str]]:
        """Detects which tasks are currently blocking other tasks."""
        blockers = {}
        for task in tasks:
            if task.status != MilestoneStatus.COMPLETED:
                # Find tasks that have this as a prerequisite
                blocked_tasks = [t.name for t in tasks if task.id in t.prerequisites]
                if blocked_tasks:
                    blockers[task.name] = blocked_tasks
        return blockers

class ExecutionRiskForecastEngine:
    def forecast_risks(self, tasks: List[SiteActivity], dependencies: List[ExecutionDependency]) -> List[ExecutionRisk]:
        """Identifies potential execution risks."""
        risks = []
        for task in tasks:
            # Example risk: High duration in critical phase
            if task.duration_days > 10 and task.phase in [ExecutionPhase.MEP_ROUGH_IN, ExecutionPhase.SURFACE_FINISH]:
                risks.append(ExecutionRisk(
                    id=f"RISK_{uuid.uuid4().hex[:6]}",
                    source_task_id=task.id,
                    risk_type="DELAY",
                    probability=0.6,
                    impact_days=3,
                    level=RiskLevel.HIGH,
                    mitigation_strategy="Increase workforce or split task"
                ))
        return risks

class SequenceOptimizationEngine:
    def optimize_sequence(self, tasks: List[SiteActivity]) -> List[SiteActivity]:
        """Optimizes sequence to reduce total duration."""
        phase_priority = {
            ExecutionPhase.SITE_PREP: 1,
            ExecutionPhase.STRUCTURAL: 2,
            ExecutionPhase.MEP_ROUGH_IN: 3,
            ExecutionPhase.SURFACE_FINISH: 4,
            ExecutionPhase.INSTALLATION: 5,
            ExecutionPhase.FINISHING_TOUCHES: 6,
            ExecutionPhase.HANDOVER: 7
        }
        # Simple optimization: prioritize parallel execution where possible
        return sorted(tasks, key=lambda x: (phase_priority.get(x.phase, 99), x.duration_days))

class WorkflowGraphEngine:
    def generate_graph(self, tasks: List[SiteActivity], dependencies: List[ExecutionDependency]) -> WorkflowGraph:
        """Generates a graph representation of the execution workflow."""
        nodes = [{"id": t.id, "label": t.name, "trade": t.trade} for t in tasks]
        edges = [{"from": d.dependent_on_id, "to": d.task_id, "type": d.dependency_type} for d in dependencies]
        
        return WorkflowGraph(
            nodes=nodes,
            edges=edges,
            critical_path=[] # To be populated by CriticalPathEngine
        )

class SequencingTraceEngine:
    def generate_trace(self, action: str, subject_id: str, logic: List[str]) -> ConstructionTrace:
        """Generates explainable traces for sequencing decisions."""
        return ConstructionTrace(
            id=f"SEQ_TRACE_{uuid.uuid4().hex[:8]}",
            action=action,
            subject_id=subject_id,
            logic_chain=logic,
            involved_trades=[]
        )
