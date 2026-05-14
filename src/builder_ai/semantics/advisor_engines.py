from typing import List, Dict, Any, Optional, Set
from src.builder_ai.models.builder_models import (
    OptimizationPlan, OptimizationTarget, ExecutionConflict, ExecutionConflictType,
    LaborRecommendation, ResourceBalance, AdvisoryTrace, RiskLevel,
    SiteActivity, LaborCrew, LaborAssignment, SiteDelivery, StagingZone,
    UnloadingSlot, Milestone, ExecutionProgress, DelayEvent, ExecutionBottleneck,
    TradeType, MilestoneStatus
)
import uuid
from datetime import datetime, timedelta

class ConstructionOptimizationEngine:
    def optimize_execution(self, activities: List[SiteActivity], target: OptimizationTarget) -> OptimizationPlan:
        """Generates a plan to optimize construction according to target."""
        original_days = sum(a.duration_days for a in activities if a.status != MilestoneStatus.COMPLETED)
        optimized_days = int(original_days * 0.85) # 15% improvement mocked
        
        actions = [
            "Parallelize non-dependent finishing works",
            "Optimize material delivery windows",
            "Shift redundant manpower to critical path tasks"
        ]
        
        return OptimizationPlan(
            id=f"OPT_{uuid.uuid4().hex[:6]}",
            target=target,
            original_estimated_days=original_days,
            optimized_estimated_days=optimized_days,
            actions=actions,
            confidence_score=0.75
        )

class ExecutionConflictResolutionEngine:
    def resolve_conflicts(self, conflicts: List[ExecutionConflict]) -> List[str]:
        """Suggests resolutions for active execution conflicts."""
        resolutions = []
        for conflict in conflicts:
            if conflict.type == ExecutionConflictType.TRADE_OVERLAP:
                resolutions.append(f"Stagger shifts for tasks: {', '.join(conflict.involved_task_ids)}")
            elif conflict.type == ExecutionConflictType.ZONE_CONGESTION:
                resolutions.append(f"Redistribute crews from high-congestion zone.")
        return resolutions

class LaborRecommendationEngine:
    def recommend_labor_changes(self, bottlenecks: List[ExecutionBottleneck], crews: List[LaborCrew]) -> List[LaborRecommendation]:
        """Recommends workforce changes to alleviate bottlenecks."""
        recommendations = []
        for bn in bottlenecks:
            recommendations.append(LaborRecommendation(
                task_id=bn.impacted_tasks[0] if bn.impacted_tasks else "UNKNOWN",
                current_crew_id=None,
                recommended_action="ADD_SKILLED_LABOR",
                impact_description=f"Reduce bottleneck impact by 2 days",
                priority=RiskLevel.HIGH
            ))
        return recommendations

class SequencingOptimizationEngine:
    def optimize_sequencing(self, tasks: List[SiteActivity]) -> List[SiteActivity]:
        """Re-sequences tasks for maximum parallelization."""
        # Simple priority sort based on phase and duration
        return sorted(tasks, key=lambda x: (x.phase, -x.duration_days))

class DelayRecoveryRecommendationEngine:
    def suggest_recovery(self, delays: List[DelayEvent]) -> List[str]:
        """Suggests strategies to recover from active delays."""
        strategies = []
        if delays:
            strategies.append("Accelerate downstream task procurement")
            strategies.append("Allocate overtime for delayed critical path items")
        return strategies

class SiteEfficiencyOptimizationEngine:
    def calculate_efficiency(self, completion: float, resource_usage: float) -> float:
        """Calculates current site execution efficiency score."""
        return (completion / resource_usage) * 100 if resource_usage > 0 else 0.0

class ContractorCoordinationSuggestionEngine:
    def coordinate_contractors(self, crews: List[LaborCrew]) -> List[str]:
        """Suggests coordination points between different trade teams."""
        suggestions = ["Hold joint safety and sequencing briefing for Civil and MEP teams."]
        return suggestions

class MaterialSchedulingOptimizationEngine:
    def optimize_material_flow(self, deliveries: List[SiteDelivery]) -> List[str]:
        """Suggests optimizations for material arrivals."""
        return ["Consolidate small deliveries to reduce unloading congestion."]

class ExecutionRiskMitigationEngine:
    def mitigate_risks(self, risks: List[Any]) -> List[str]:
        """Suggests mitigation actions for identified execution risks."""
        return ["Implement pre-installation moisture validation for all wooden finishes."]

class ExecutionReasoningTraceEngine:
    def generate_advisory_trace(self, rec_type: str, subject_id: str, logic: List[str]) -> AdvisoryTrace:
        """Generates explainable traces for advisor decisions."""
        return AdvisoryTrace(
            id=f"ADV_TRACE_{uuid.uuid4().hex[:8]}",
            recommendation_type=rec_type,
            subject_id=subject_id,
            logic_chain=logic,
            data_sources=["BUILDER_INTELLIGENCE_CORE"]
        )

class MultiDomainExecutionOrchestrator:
    def orchestrate_execution(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Coordinates cross-domain data for advisor processing."""
        return {"status": "ORCHESTRATED", "domains": list(data.keys())}

class ProductivityOptimizationEngine:
    def optimize_productivity(self, performance: List[Any]) -> List[str]:
        """Suggests ways to improve contractor execution speed."""
        return ["Provide specialized tool kit to Electrical team to accelerate wiring."]

class ResourceBalancingEngine:
    def balance_resources(self, requirements: Dict[str, float], availability: Dict[str, float]) -> List[ResourceBalance]:
        """Identifies resource gaps and surpluses."""
        balances = []
        for cat, req in requirements.items():
            avail = availability.get(cat, 0.0)
            balances.append(ResourceBalance(
                category=cat,
                available=avail,
                required=req,
                is_balanced=avail >= req,
                surplus_deficit=avail - req
            ))
        return balances

class SmartExecutionAdvisorEngine:
    def provide_advice(self, site_status: Dict[str, Any]) -> List[str]:
        """Master advisor providing high-level execution guidance."""
        advice = ["Focus on MEP rough-in completion this week to unblock finishing works."]
        return advice

class DynamicRecoveryOptimizationEngine:
    def adapt_recovery(self, plan: RecoveryPlan, live_progress: float) -> RecoveryPlan:
        """Adapts a recovery plan based on real-time feedback."""
        if live_progress < 10.0:
            plan.confidence_level -= 0.1
        return plan
