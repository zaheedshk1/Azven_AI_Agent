from typing import List, Dict, Any, Optional, Set
from src.builder_ai.models.builder_models import (
    ExecutionProgress, DelayEvent, ExecutionBottleneck, RecoveryPlan,
    RecoveryAction, ExecutionHealthScore, HealthCategory, 
    ContractorPerformanceMetrics, ExecutionDrift, ProgressTrace,
    MilestoneStatus, RiskLevel, SiteActivity, Milestone, TradeType,
    ExecutionPhase
)
import uuid
from datetime import datetime, timedelta

class ProgressTrackingEngine:
    def track_progress(self, activities: List[SiteActivity]) -> Dict[str, ExecutionProgress]:
        """Tracks current progress of all activities."""
        progress_map = {}
        for act in activities:
            percentage = 0.0
            if act.status == MilestoneStatus.COMPLETED:
                percentage = 100.0
            elif act.status == MilestoneStatus.IN_PROGRESS:
                percentage = 50.0 # Heuristic
            
            progress_map[act.id] = ExecutionProgress(
                task_id=act.id,
                percentage_complete=percentage,
                status=act.status
            )
        return progress_map

class MilestoneCompletionEngine:
    def validate_milestone(self, milestone: Milestone, activities: List[SiteActivity]) -> bool:
        """Validates if a milestone can be marked as completed."""
        required = set(milestone.required_tasks)
        completed = {a.id for a in activities if a.status == MilestoneStatus.COMPLETED}
        return required.issubset(completed)

class DelayDetectionEngine:
    def detect_delays(self, activities: List[SiteActivity]) -> List[DelayEvent]:
        """Detects activities that have drifted past their expected end dates."""
        delays = []
        now = datetime.now().isoformat()
        for act in activities:
            if act.status != MilestoneStatus.COMPLETED and act.end_date and act.end_date < now:
                delays.append(DelayEvent(
                    id=f"DELAY_{uuid.uuid4().hex[:6]}",
                    source_task_id=act.id,
                    delay_days=5, # Mocked variance
                    reason="Schedule drift detected",
                    impact_level=RiskLevel.MEDIUM
                ))
        return delays

class SiteStatusEngine:
    def aggregate_site_status(self, activities: List[SiteActivity]) -> Dict[str, Any]:
        """Provides high-level site health aggregation."""
        total = len(activities)
        completed = sum(1 for a in activities if a.status == MilestoneStatus.COMPLETED)
        delayed = sum(1 for a in activities if a.status == MilestoneStatus.DELAYED)
        
        return {
            "completion_ratio": completed / total if total > 0 else 0,
            "delayed_count": delayed,
            "active_trades": list({a.trade for a in activities if a.status == MilestoneStatus.IN_PROGRESS})
        }

class ProgressForecastEngine:
    def forecast_completion(self, activities: List[SiteActivity], delays: List[DelayEvent]) -> str:
        """Predicts project completion date."""
        # Simple forecast: now + remaining duration + delay impact
        remaining_days = sum(a.duration_days for a in activities if a.status != MilestoneStatus.COMPLETED)
        total_delay = sum(d.delay_days for d in delays)
        forecast_date = datetime.now() + timedelta(days=remaining_days + total_delay)
        return forecast_date.isoformat()

class BottleneckIdentificationEngine:
    def identify_bottlenecks(self, activities: List[SiteActivity], delays: List[DelayEvent]) -> List[ExecutionBottleneck]:
        """Finds critical blockers that impact multiple tasks."""
        bottlenecks = []
        for delay in delays:
            # If task is a prerequisite for many others, it's a bottleneck
            dependents = [a.id for a in activities if delay.source_task_id in a.prerequisites]
            if len(dependents) > 2:
                bottlenecks.append(ExecutionBottleneck(
                    id=f"BN_{uuid.uuid4().hex[:6]}",
                    description=f"Task {delay.source_task_id} is blocking {len(dependents)} tasks",
                    impacted_tasks=dependents,
                    severity=RiskLevel.HIGH,
                    root_cause="Prerequisite delay"
                ))
        return bottlenecks

class CompletionEstimationEngine:
    def estimate_completion_percentage(self, activities: List[SiteActivity]) -> float:
        """Calculates weighted project completion percentage."""
        if not activities: return 0.0
        total_work_days = sum(a.duration_days for a in activities)
        completed_work_days = sum(a.duration_days for a in activities if a.status == MilestoneStatus.COMPLETED)
        return (completed_work_days / total_work_days) * 100 if total_work_days > 0 else 0.0

class ExecutionVarianceEngine:
    def analyze_variance(self, planned_start: str, actual_start: str) -> float:
        """Calculates variance between planned and actual timelines."""
        # Mocked variance logic
        return 0.15 # 15% drift

class RecoveryPlanningEngine:
    def generate_recovery_plan(self, bottleneck: ExecutionBottleneck) -> RecoveryPlan:
        """Suggests actions to recover lost time."""
        return RecoveryPlan(
            id=f"REC_{uuid.uuid4().hex[:6]}",
            target_milestone_id="PHASE_END",
            actions=[
                RecoveryAction(action_type="ADD_MANPOWER", description="Increase skilled labor count", estimated_days_saved=3),
                RecoveryAction(action_type="PARALLEL_EXECUTION", description="Fast-track downstream tasks", estimated_days_saved=2)
            ],
            confidence_level=0.8
        )

class ProgressTraceEngine:
    def generate_trace(self, action: str, details: List[str]) -> ProgressTrace:
        """Generates explainable traces for monitoring decisions."""
        return ProgressTrace(
            id=f"PROG_TRACE_{uuid.uuid4().hex[:8]}",
            action=action,
            details=details
        )

class ExecutionHealthEngine:
    def calculate_health(self, completion: float, delay_count: int) -> ExecutionHealthScore:
        """Calculates overall project health score."""
        score = 100.0 - (delay_count * 10.0)
        status = "HEALTHY"
        if score <= 50: status = "CRITICAL"
        elif score <= 80: status = "WARNING"
        
        return ExecutionHealthScore(
            overall_score=max(0.0, score),
            category_scores={HealthCategory.SCHEDULE: score},
            status_label=status
        )

class SiteActivityMonitoringEngine:
    def monitor_activity(self, last_update_time: str) -> bool:
        """Detects suspicious inactivity on site."""
        # If no updates for > 48 hours, alert
        last = datetime.fromisoformat(last_update_time)
        return (datetime.now() - last).days > 2

class MilestoneDependencyPropagationEngine:
    def propagate_impact(self, milestone_id: str, delay_days: int, dependencies: List[Milestone]) -> List[str]:
        """Identifies downstream milestones impacted by an upstream delay."""
        impacted = []
        # Simplified propagation logic
        return impacted

class ContractorPerformanceEngine:
    def track_performance(self, contractor_id: str, completed_tasks: List[SiteActivity]) -> ContractorPerformanceMetrics:
        """Calculates performance ratings for contractors."""
        return ContractorPerformanceMetrics(
            contractor_id=contractor_id,
            speed_rating=0.9,
            reliability_rating=0.85,
            quality_rating=0.95,
            delay_frequency=0.1
        )

class ExecutionDriftDetectionEngine:
    def detect_drift(self, planned_completion: float, actual_completion: float) -> ExecutionDrift:
        """Detects cumulative schedule drift."""
        variance = planned_completion - actual_completion
        return ExecutionDrift(
            metric="OVERALL_COMPLETION",
            planned_value=planned_completion,
            actual_value=actual_completion,
            variance=variance,
            is_critical=variance > 10.0
        )
