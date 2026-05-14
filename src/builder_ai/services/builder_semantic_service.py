from typing import List, Dict, Any, Optional
from datetime import datetime
from src.builder_ai.ontology.construction_ontology import ConstructionOntologyEngine
from src.builder_ai.semantics.execution_engines import (
    TradeClassificationEngine, LaborSemanticEngine, DependencySemanticEngine,
    ConstructionTraceEngine
)
from src.builder_ai.semantics.context_engines import (
    ContractorProfileEngine, SiteZoneSemanticEngine, ExecutionMetadataEngine
)
from src.builder_ai.semantics.sequencing_engines import (
    ConstructionSequencingEngine, TradeDependencyEngine, InstallationOrderingEngine,
    MilestoneTrackingEngine, ParallelWorkflowEngine, CriticalPathEngine,
    DelayPropagationEngine, TaskBlockingEngine, ExecutionRiskForecastEngine,
    SequenceOptimizationEngine, WorkflowGraphEngine, SequencingTraceEngine
)
from src.builder_ai.semantics.monitoring_engines import (
    ProgressTrackingEngine, MilestoneCompletionEngine, DelayDetectionEngine,
    SiteStatusEngine, ProgressForecastEngine, BottleneckIdentificationEngine,
    CompletionEstimationEngine, ExecutionVarianceEngine, RecoveryPlanningEngine,
    ProgressTraceEngine, ExecutionHealthEngine, SiteActivityMonitoringEngine,
    MilestoneDependencyPropagationEngine, ContractorPerformanceEngine,
    ExecutionDriftDetectionEngine
)
from src.builder_ai.semantics.labor_engines import (
    LaborCoordinationEngine, WorkforceAllocationEngine, TradeSchedulingEngine,
    SiteWorkloadBalancer, CrewDependencyEngine, ShiftCoordinationEngine,
    ContractorAvailabilityEngine, ProductivityForecastEngine, LaborConflictEngine,
    WorkforceOptimizationEngine, SiteCongestionEngine, WorkforceTraceEngine
)
from src.builder_ai.semantics.logistics_engines import (
    DeliverySchedulingEngine, MaterialStagingEngine, InstallationReadinessEngine as LogisticsReadinessEngine,
    StorageZoneEngine, DeliveryDependencyEngine, SiteAccessPlanningEngine,
    InventorySiteMappingEngine, LogisticsSequencingEngine, MaterialConsumptionForecastEngine,
    DeliveryRiskPropagationEngine, UnloadingCoordinationEngine, SiteLogisticsTraceEngine
)
from src.builder_ai.semantics.installation_engines import (
    InstallationSequencingEngine, ToolRequirementEngine, SurfacePreparationValidationEngine,
    InstallationDependencyEngine, FinishProtectionEngine, InstallationRiskEngine,
    ReworkPreventionEngine, QualityCheckpointEngine, ContractorExecutionGuidanceEngine,
    InstallationTraceEngine, InstallationReadinessEngine, InstallationEnvironmentEngine,
    PostInstallationValidationEngine, InstallationConflictEngine
)
from src.builder_ai.semantics.advisor_engines import (
    ConstructionOptimizationEngine, ExecutionConflictResolutionEngine, LaborRecommendationEngine,
    SequencingOptimizationEngine, DelayRecoveryRecommendationEngine, SiteEfficiencyOptimizationEngine,
    ContractorCoordinationSuggestionEngine, MaterialSchedulingOptimizationEngine, ExecutionRiskMitigationEngine,
    ExecutionReasoningTraceEngine, MultiDomainExecutionOrchestrator, ProductivityOptimizationEngine,
    ResourceBalancingEngine, SmartExecutionAdvisorEngine, DynamicRecoveryOptimizationEngine
)
from src.builder_ai.semantics.realtime_engines import (
    RealTimeSiteMonitoringEngine, LiveExecutionTrackingEngine, RealTimeLaborCoordinationEngine,
    DelayAlertBroadcastEngine, SiteEventSynchronizationEngine, DynamicScheduleUpdateEngine,
    LiveWorkflowAdaptationEngine, RealTimeExecutionTraceEngine, ConstructionWebSocketManager,
    LiveCoordinationIntelligenceEngine, LiveMilestoneMonitoringEngine, DynamicRecoverySynchronizationEngine,
    LiveContractorActivityEngine, EventDrivenExecutionOrchestrator, SiteHealthMonitoringEngine
)
from src.builder_ai.semantics.coordination_engines import (
    MultiAgentExecutionOrchestrator, ConstructionCoordinationEngine, AgentSynchronizationEngine,
    ExecutionConsensusEngine, CrossAgentDependencyEngine, BudgetExecutionPropagationEngine,
    ProcurementExecutionSyncEngine, ConstructionRecoveryCoordinator, UnifiedExecutionReasoningEngine,
    CoordinationConflictResolutionEngine, AgentPriorityNegotiationEngine, MultiAgentMilestoneEngine,
    SharedExecutionContextEngine
)
from src.builder_ai.models.builder_models import (
    SiteActivity, Milestone, ExecutionDependency, ExecutionRisk, 
    DelayPropagation, WorkflowGraph, LaborCrew, ShiftSchedule,
    LaborAssignment, SiteZoneCongestion, SiteDelivery, UnloadingSlot,
    StagingZone, SiteInventory, MaterialConsumption, LogisticsRisk,
    SurfaceCondition, InstallationEnvironment, QualityCheckpoint,
    InstallationStep, InstallationRisk as InstRisk, FinishProtection,
    ExecutionProgress, DelayEvent, ExecutionBottleneck, RecoveryPlan, ExecutionHealthScore,
    OptimizationPlan, OptimizationTarget, ExecutionConflict, LaborRecommendation, ResourceBalance,
    SiteEvent, RealTimeAlert, LiveSiteStatus, AgentType, CoordinationMessage, ExecutionConsensus, MultiAgentTrace
)

class BuilderSemanticService:
    def __init__(self):
        self.ontology_engine = ConstructionOntologyEngine()
        self.trade_engine = TradeClassificationEngine()
        self.labor_engine = LaborSemanticEngine()
        self.dependency_engine = DependencySemanticEngine()
        self.trace_engine = ConstructionTraceEngine()
        self.contractor_engine = ContractorProfileEngine()
        self.zone_engine = SiteZoneSemanticEngine()
        self.metadata_engine = ExecutionMetadataEngine()
        
        # Sequencing Engines
        self.sequencing_engine = ConstructionSequencingEngine()
        self.trade_dep_engine = TradeDependencyEngine()
        self.install_order_engine = InstallationOrderingEngine()
        self.milestone_engine = MilestoneTrackingEngine()
        self.parallel_engine = ParallelWorkflowEngine()
        self.critical_path_engine = CriticalPathEngine()
        self.delay_engine = DelayPropagationEngine()
        self.blocking_engine = TaskBlockingEngine()
        self.risk_engine = ExecutionRiskForecastEngine()
        self.optimization_engine = SequenceOptimizationEngine()
        self.graph_engine = WorkflowGraphEngine()
        self.seq_trace_engine = SequencingTraceEngine()

        # Labor Engines
        self.labor_coord_engine = LaborCoordinationEngine()
        self.workforce_alloc_engine = WorkforceAllocationEngine()
        self.trade_sched_engine = TradeSchedulingEngine()
        self.workload_balance_engine = SiteWorkloadBalancer()
        self.crew_dep_engine = CrewDependencyEngine()
        self.shift_coord_engine = ShiftCoordinationEngine()
        self.contractor_avail_engine = ContractorAvailabilityEngine()
        self.prod_forecast_engine = ProductivityForecastEngine()
        self.labor_conflict_engine = LaborConflictEngine()
        self.workforce_opt_engine = WorkforceOptimizationEngine()
        self.congestion_engine = SiteCongestionEngine()
        self.workforce_trace_engine = WorkforceTraceEngine()

        # Logistics Engines
        self.delivery_sched_engine = DeliverySchedulingEngine()
        self.staging_engine = MaterialStagingEngine()
        self.logistics_ready_engine = LogisticsReadinessEngine()
        self.storage_engine = StorageZoneEngine()
        self.delivery_dep_engine = DeliveryDependencyEngine()
        self.access_plan_engine = SiteAccessPlanningEngine()
        self.inv_map_engine = InventorySiteMappingEngine()
        self.logistics_seq_engine = LogisticsSequencingEngine()
        self.consumption_forecast_engine = MaterialConsumptionForecastEngine()
        self.delivery_risk_engine = DeliveryRiskPropagationEngine()
        self.unloading_coord_engine = UnloadingCoordinationEngine()
        self.logistics_trace_engine = SiteLogisticsTraceEngine()

        # Installation Engines
        self.inst_seq_engine = InstallationSequencingEngine()
        self.tool_engine = ToolRequirementEngine()
        self.surface_engine = SurfacePreparationValidationEngine()
        self.inst_dep_engine = InstallationDependencyEngine()
        self.protection_engine = FinishProtectionEngine()
        self.inst_risk_engine = InstallationRiskEngine()
        self.rework_engine = ReworkPreventionEngine()
        self.quality_engine = QualityCheckpointEngine()
        self.guidance_engine = ContractorExecutionGuidanceEngine()
        self.inst_trace_engine = InstallationTraceEngine()
        self.inst_ready_engine = InstallationReadinessEngine()
        self.env_engine = InstallationEnvironmentEngine()
        self.post_val_engine = PostInstallationValidationEngine()
        self.inst_conflict_engine = InstallationConflictEngine()

        # Monitoring Engines
        self.progress_track_engine = ProgressTrackingEngine()
        self.milestone_val_engine = MilestoneCompletionEngine()
        self.delay_detect_engine = DelayDetectionEngine()
        self.site_status_engine = SiteStatusEngine()
        self.prog_forecast_engine = ProgressForecastEngine()
        self.bottleneck_engine = BottleneckIdentificationEngine()
        self.comp_estimate_engine = CompletionEstimationEngine()
        self.variance_engine = ExecutionVarianceEngine()
        self.recovery_engine = RecoveryPlanningEngine()
        self.prog_trace_engine = ProgressTraceEngine()
        self.health_engine = ExecutionHealthEngine()
        self.activity_mon_engine = SiteActivityMonitoringEngine()
        self.milestone_prop_engine = MilestoneDependencyPropagationEngine()
        self.cont_perf_engine = ContractorPerformanceEngine()
        self.drift_engine = ExecutionDriftDetectionEngine()

        # Advisor & Optimization Engines
        self.master_opt_engine = ConstructionOptimizationEngine()
        self.conflict_resolver = ExecutionConflictResolutionEngine()
        self.labor_rec_engine = LaborRecommendationEngine()
        self.seq_opt_engine = SequencingOptimizationEngine()
        self.recov_rec_engine = DelayRecoveryRecommendationEngine()
        self.site_eff_engine = SiteEfficiencyOptimizationEngine()
        self.cont_coord_engine = ContractorCoordinationSuggestionEngine()
        self.mat_opt_engine = MaterialSchedulingOptimizationEngine()
        self.risk_mit_engine = ExecutionRiskMitigationEngine()
        self.adv_trace_engine = ExecutionReasoningTraceEngine()
        self.multi_domain_orch = MultiDomainExecutionOrchestrator()
        self.prod_opt_engine = ProductivityOptimizationEngine()
        self.res_balance_engine = ResourceBalancingEngine()
        self.exec_advisor = SmartExecutionAdvisorEngine()
        self.dyn_recov_engine = DynamicRecoveryOptimizationEngine()

        # Real-Time Engines
        self.live_mon_engine = RealTimeSiteMonitoringEngine()
        self.live_track_engine = LiveExecutionTrackingEngine()
        self.live_labor_engine = RealTimeLaborCoordinationEngine()
        self.alert_engine = DelayAlertBroadcastEngine()
        self.event_sync_engine = SiteEventSynchronizationEngine()
        self.sched_update_engine = DynamicScheduleUpdateEngine()
        self.workflow_adapt_engine = LiveWorkflowAdaptationEngine()
        self.live_trace_engine = RealTimeExecutionTraceEngine()
        self.ws_manager = ConstructionWebSocketManager()
        self.live_coord_engine = LiveCoordinationIntelligenceEngine()
        self.live_milestone_engine = LiveMilestoneMonitoringEngine()
        self.live_recov_engine = DynamicRecoverySynchronizationEngine()
        self.live_cont_engine = LiveContractorActivityEngine()
        self.live_orch_engine = EventDrivenExecutionOrchestrator()
        self.live_health_engine = SiteHealthMonitoringEngine()

        # Multi-Agent Coordination Engines
        self.multi_agent_orch = MultiAgentExecutionOrchestrator()
        self.coord_engine = ConstructionCoordinationEngine()
        self.sync_engine = AgentSynchronizationEngine()
        self.consensus_engine = ExecutionConsensusEngine()
        self.cross_dep_engine = CrossAgentDependencyEngine()
        self.budget_prop_engine = BudgetExecutionPropagationEngine()
        self.proc_sync_engine = ProcurementExecutionSyncEngine()
        self.recov_coord = ConstructionRecoveryCoordinator()
        self.unified_reasoning = UnifiedExecutionReasoningEngine()
        self.coord_conflict_resolver = CoordinationConflictResolutionEngine()
        self.priority_negotiator = AgentPriorityNegotiationEngine()
        self.multi_agent_milestone = MultiAgentMilestoneEngine()
        self.shared_ctx_engine = SharedExecutionContextEngine()

    def handle_live_event(self, event: SiteEvent, activities: List[SiteActivity], crews: List[LaborCrew]) -> Dict[str, Any]:
        """Processes a live site event and coordinates updates."""
        sync_status = self.event_sync_engine.synchronize_event(event)
        orch_status = self.live_orch_engine.orchestrate_event(event)
        alerts = self.live_labor_engine.coordinate_labor_live(event, crews)
        
        if event.type == SiteEventType.DELAY_FLAGGED:
            alerts.append(self.alert_engine.broadcast_delay(event))
            
        updated_tasks = self.sched_update_engine.update_schedule_live(event, activities)
        adaptation = self.workflow_adapt_engine.adapt_workflow(event)
        
        return {
            "sync_status": sync_status,
            "alerts": [a.model_dump() for a in alerts],
            "workflow_adaptation": adaptation,
            "status": "PROCESSED"
        }

    def get_live_site_status(self, activities: List[SiteActivity], crews: List[LaborCrew]) -> Dict[str, Any]:
        """Provides a real-time status snapshot."""
        status = self.live_mon_engine.monitor_site(activities, crews)
        return status.model_dump()

    def analyze_realtime_health(self, events: List[SiteEvent]) -> str:
        """Analyzes site health based on live event stream."""
        return self.live_health_engine.analyze_health_live(events)

    def analyze_execution_optimization(self, activities: List[SiteActivity], target: OptimizationTarget) -> Dict[str, Any]:
        """Provides holistic execution optimization and advisory."""
        opt_plan = self.master_opt_engine.optimize_execution(activities, target)
        sequencing = self.seq_opt_engine.optimize_sequencing(activities)
        
        # Cross-domain advice
        site_status = {"activities_count": len(activities)}
        general_advice = self.exec_advisor.provide_advice(site_status)
        
        return {
            "optimization_plan": opt_plan.model_dump(),
            "optimized_sequencing": [s.model_dump() for s in sequencing],
            "master_advice": general_advice,
            "status": "SUCCESS"
        }

    def resolve_execution_conflicts(self, conflicts: List[ExecutionConflict]) -> List[str]:
        """Resolves active site execution conflicts."""
        return self.conflict_resolver.resolve_conflicts(conflicts)

    def recommend_labor_adjustments(self, bottlenecks: List[ExecutionBottleneck], crews: List[LaborCrew]) -> List[Dict[str, Any]]:
        """Recommends workforce changes."""
        recs = self.labor_rec_engine.recommend_labor_changes(bottlenecks, crews)
        return [r.model_dump() for r in recs]

    def analyze_execution_progress(self, activities: List[SiteActivity]) -> Dict[str, Any]:
        """Provides comprehensive execution monitoring intelligence."""
        progress = self.progress_track_engine.track_progress(activities)
        delays = self.delay_detect_engine.detect_delays(activities)
        site_status = self.site_status_engine.aggregate_site_status(activities)
        forecast = self.prog_forecast_engine.forecast_completion(activities, delays)
        bottlenecks = self.bottleneck_engine.identify_bottlenecks(activities, delays)
        overall_completion = self.comp_estimate_engine.estimate_completion_percentage(activities)
        health = self.health_engine.calculate_health(overall_completion, len(delays))
        
        recovery_plans = [self.recovery_engine.generate_recovery_plan(b) for b in bottlenecks]
        
        return {
            "overall_completion_percentage": overall_completion,
            "site_health": health.model_dump(),
            "forecasted_completion_date": forecast,
            "active_delays": [d.model_dump() for d in delays],
            "identified_bottlenecks": [b.model_dump() for b in bottlenecks],
            "suggested_recovery_plans": [p.model_dump() for p in recovery_plans],
            "site_status_summary": site_status,
            "task_progress_map": {tid: p.model_dump() for tid, p in progress.items()}
        }

    def analyze_installation(self, task: SiteActivity, condition: SurfaceCondition, env: InstallationEnvironment, tools: List[str]) -> Dict[str, Any]:
        """Provides full installation intelligence."""
        steps = self.inst_seq_engine.sequence_installation(task.name)
        tool_status = self.tool_engine.check_tools(steps, tools)
        surface_status = self.surface_engine.validate_surface(condition, task.name)
        risks = self.inst_risk_engine.detect_risks(task, env)
        checkpoints = self.quality_engine.generate_checkpoints(task.name)
        guidance = self.guidance_engine.generate_guidance(task, risks)
        
        return {
            "execution_steps": [s.model_dump() for s in steps],
            "tool_status": tool_status,
            "surface_status": surface_status,
            "risks": [r.model_dump() for r in risks],
            "checkpoints": [c.model_dump() for c in checkpoints],
            "contractor_guidance": guidance,
            "readiness": self.inst_ready_engine.verify_readiness(task, condition, tools)
        }

    def analyze_site_logistics(self, deliveries: List[SiteDelivery], zones: List[StagingZone], slots: List[UnloadingSlot]) -> Dict[str, Any]:
        """Provides full site logistics intelligence."""
        storage_analysis = self.storage_engine.analyze_storage(zones)
        access_plan = self.access_plan_engine.plan_access(slots, deliveries)
        optimized_sequence = self.logistics_seq_engine.optimize_sequence(deliveries)
        
        return {
            "storage_analysis": storage_analysis,
            "access_plan": access_plan,
            "optimized_deliveries": [d.model_dump() for d in optimized_sequence]
        }

    def schedule_site_delivery(self, delivery: SiteDelivery, site_ready_date: str) -> Dict[str, Any]:
        """Schedules a site delivery."""
        scheduled = self.delivery_sched_engine.schedule_delivery(delivery, site_ready_date)
        return scheduled.model_dump()

    def analyze_staging_readiness(self, task: SiteActivity, inventory: List[SiteInventory]) -> Dict[str, Any]:
        """Verifies staging and installation readiness."""
        return self.install_ready_engine.verify_readiness(task, inventory)

    def analyze_workforce(self, crews: List[LaborCrew], tasks: List[SiteActivity], assignments: List[LaborAssignment]) -> Dict[str, Any]:
        """Provides full workforce orchestration intelligence."""
        coordination = self.labor_coord_engine.coordinate_trades(crews, tasks)
        utilization = self.workload_balance_engine.balance_workload(crews, assignments)
        blockers = self.crew_dep_engine.detect_crew_blockers(assignments, tasks)
        forecasts = self.prod_forecast_engine.forecast_productivity(tasks, assignments)
        conflicts = self.labor_conflict_engine.detect_conflicts(assignments, tasks)
        
        return {
            "coordination": coordination,
            "utilization": utilization,
            "crew_blockers": blockers,
            "productivity_forecasts": [f.model_dump() for f in forecasts],
            "labor_conflicts": conflicts
        }

    def allocate_labor(self, tasks: List[SiteActivity], crews: List[LaborCrew]) -> List[Dict[str, Any]]:
        """Allocates labor based on site requirements."""
        assignments = self.workforce_alloc_engine.allocate_workforce(tasks, crews)
        return [a.model_dump() for a in assignments]

    def analyze_site_congestion(self, zones: List[SiteZoneCongestion]) -> Dict[str, Any]:
        """Analyzes site for congestion risks."""
        return self.congestion_engine.analyze_congestion(zones)

    def optimize_workforce_deployment(self, assignments: List[LaborAssignment]) -> List[Dict[str, Any]]:
        """Optimizes labor deployment to reduce delays."""
        optimized = self.workforce_opt_engine.optimize_workforce(assignments)
        return [a.model_dump() for a in optimized]

    def analyze_execution_ontology(self) -> Dict[str, Any]:
        return self.ontology_engine.analyze_ontology()

    def analyze_sequencing(self, tasks: List[SiteActivity]) -> Dict[str, Any]:
        """Provides full sequencing intelligence."""
        sequenced_tasks = self.sequencing_engine.analyze_sequence(tasks)
        dependencies = self.trade_dep_engine.resolve_dependencies(tasks)
        parallel_opps = self.parallel_engine.identify_parallel_opportunities(tasks)
        critical_path = self.critical_path_engine.calculate_critical_path(tasks, dependencies)
        risks = self.risk_engine.forecast_risks(tasks, dependencies)
        blockers = self.blocking_engine.detect_blockers(tasks)
        
        graph = self.graph_engine.generate_graph(tasks, dependencies)
        graph.critical_path = critical_path
        
        return {
            "sequenced_tasks": [t.model_dump() for t in sequenced_tasks],
            "dependencies": [d.model_dump() for d in dependencies],
            "parallel_opportunities": parallel_opps,
            "critical_path": critical_path,
            "risks": [r.model_dump() for r in risks],
            "blockers": blockers,
            "workflow_graph": graph.model_dump()
        }

    def forecast_delay(self, task_id: str, delay_days: int, tasks: List[SiteActivity], dependencies: List[ExecutionDependency]) -> Dict[str, Any]:
        """Forecasts delay impact."""
        impact = self.delay_engine.forecast_delay_impact(task_id, delay_days, tasks, dependencies)
        return impact.model_dump()

    def optimize_workflow(self, tasks: List[SiteActivity]) -> List[Dict[str, Any]]:
        """Optimizes the execution workflow."""
        optimized = self.optimization_engine.optimize_sequence(tasks)
        return [t.model_dump() for t in optimized]

    def update_milestones(self, milestones: List[Milestone], tasks: List[SiteActivity]) -> List[Dict[str, Any]]:
        """Updates status for all milestones."""
        updated = []
        for m in milestones:
            updated.append(self.milestone_engine.update_milestone_status(m, tasks).model_dump())
        return updated

    def analyze_site_activity(self, activity_data: Dict[str, Any]) -> Dict[str, Any]:
        """Performs comprehensive semantic analysis of a site activity."""
        name = activity_data.get("name", "Unnamed Activity")
        trade = self.trade_engine.classify_activity(name)
        labor = self.labor_engine.infer_labor_requirements(name, activity_data.get("complexity", "MEDIUM"))
        metadata = self.metadata_engine.generate_task_metadata(name)
        
        logic = [
            f"Classified activity as {trade.value}.",
            f"Inferred labor requirements for {len(labor)} roles.",
            f"Generated execution metadata with {len(metadata.get('inspection_checkpoints', []))} checkpoints."
        ]
        
        trace = self.trace_engine.generate_trace("ACTIVITY_ANALYSIS", name, logic, [trade])
        
        return {
            "trade": trade,
            "labor_requirements": labor,
            "metadata": metadata,
            "trace": trace.model_dump(),
            "status": "SUCCESS"
        }

    def get_dependencies(self, activities: List[str]) -> List[Dict[str, Any]]:
        return self.dependency_engine.identify_dependencies(activities)

    def profile_contractor(self, contractor_data: Dict[str, Any]) -> Dict[str, Any]:
        profile = self.contractor_engine.create_profile(contractor_data)
        return {"profile": profile.model_dump(), "status": "SUCCESS"}

    def analyze_multi_agent_coordination(self, source_agent: AgentType, event_data: Dict[str, Any]) -> Dict[str, Any]:
        """Provides comprehensive multi-agent coordination analysis."""
        traces = self.multi_agent_orch.orchestrate_coordination(source_agent, event_data)
        impact = self.coord_engine.coordinate_site_impact(event_data)
        reasoning = self.unified_reasoning.reason_about_coordination(event_data)
        dependencies = self.cross_dep_engine.resolve_cross_dependencies(event_data.get("id", "TASK_01"))
        
        return {
            "traces": [t.model_dump() for t in traces],
            "site_impact": impact,
            "reasoning": reasoning,
            "dependencies": dependencies,
            "status": "SUCCESS"
        }

    def sync_multi_agent_state(self, message: CoordinationMessage) -> Dict[str, Any]:
        """Synchronizes state across agents."""
        success = self.sync_engine.synchronize_agents(message)
        return {"sync_success": success, "timestamp": datetime.now().isoformat()}

    def seek_multi_agent_consensus(self, proposal: Dict[str, Any], stakeholders: List[AgentType]) -> Dict[str, Any]:
        """Manages cross-agent consensus."""
        consensus = self.consensus_engine.seek_consensus(proposal, stakeholders)
        return consensus.model_dump()

    def resolve_multi_agent_conflicts(self, conflicts: List[ExecutionConflict]) -> List[str]:
        """Resolves cross-agent priority conflicts."""
        return self.coord_conflict_resolver.resolve_coordination_conflicts(conflicts)

    def coordinate_multi_agent_recovery(self, delay_event: Dict[str, Any]) -> Dict[str, Any]:
        """Coordinates multi-agent recovery strategy."""
        plan = self.recov_coord.coordinate_recovery(delay_event)
        return plan.model_dump()

    def get_multi_agent_dashboard(self, session_id: str) -> Dict[str, Any]:
        """Aggregates data for the multi-agent coordination dashboard."""
        shared_ctx = self.shared_ctx_engine.get_shared_context(session_id)
        
        # Mocking coordination activity
        activity = [
            {"id": "ACT_01", "agent": AgentType.ARCHITECTURAL, "action": "Design Revision Approved", "time": "10:00 AM"},
            {"id": "ACT_02", "agent": AgentType.VENDOR, "action": "Material Shipment Dispatched", "time": "11:30 AM"},
            {"id": "ACT_03", "agent": AgentType.BUILDER, "action": "Sequencing Optimization Triggered", "time": "12:15 PM"}
        ]
        
        return {
            "shared_context": shared_ctx,
            "coordination_activity": activity,
            "consensus_pending": [],
            "cross_agent_risks": [
                {"agent": AgentType.PROCUREMENT, "risk": "Supply chain disruption impacting Zone B", "severity": "HIGH"}
            ]
        }

    def get_dashboard_live(self, session_id: str) -> Dict[str, Any]:
        """Provides a comprehensive snapshot for the live dashboard."""
        # Mocking some base data for demo if no project exists in session
        # In a real app, we'd fetch activities, crews, etc. based on session_id
        activities = [
            SiteActivity(id="A1", name="Foundation", trade=TradeType.CIVIL, phase=ExecutionPhase.STRUCTURAL, duration_days=10, labor_required={LaborCategory.SKILLED: 5}, status=MilestoneStatus.COMPLETED),
            SiteActivity(id="A2", name="Columns", trade=TradeType.CIVIL, phase=ExecutionPhase.STRUCTURAL, duration_days=5, labor_required={LaborCategory.SKILLED: 3}, status=MilestoneStatus.IN_PROGRESS, prerequisites=["A1"]),
            SiteActivity(id="A3", name="Electrical Rough-in", trade=TradeType.ELECTRICAL, phase=ExecutionPhase.MEP_ROUGH_IN, duration_days=3, labor_required={LaborCategory.SPECIALIST: 2}, status=MilestoneStatus.PENDING, prerequisites=["A2"])
        ]
        
        crews = [
            LaborCrew(id="C1", name="Main Civil Crew", trade=TradeType.CIVIL, supervisor_id="S1", members_count=10, skill_distribution={LaborCategory.SKILLED: 5, LaborCategory.HELPER: 5}, current_task_id="A2")
        ]
        
        deliveries = [
            SiteDelivery(id="D1", material_name="Cement", quantity=500, unit="bags", estimated_arrival=datetime.now().isoformat(), status=DeliveryStatus.ARRIVED, vendor_id="V1")
        ]
        
        zones = [
            StagingZone(id="Z1", name="North Staging", max_capacity=1000, current_load=200, supported_materials=["Cement"])
        ]

        progress = self.analyze_execution_progress(activities)
        sequencing = self.analyze_sequencing(activities)
        workforce = self.analyze_workforce(crews, activities, [])
        logistics = self.analyze_site_logistics(deliveries, zones, [])
        optimization = self.analyze_execution_optimization(activities, OptimizationTarget.DURATION)
        
        # Simple trace for the dashboard
        trace = ConstructionTrace(
            id="T-" + session_id[:4],
            action="DASHBOARD_REFRESH",
            subject_id="SITE_CORE",
            logic_chain=["Aggregated progress metrics", "Updated critical path", "Synced labor utilization"],
            involved_trades=[TradeType.CIVIL, TradeType.ELECTRICAL]
        )

        # Enhance progress data with UI-specific fields
        progress["floor_progress"] = [
            {"floor": "Ground Floor", "progress": 85, "status": "STABLE"},
            {"floor": "First Floor", "progress": 62, "status": "WARNING"},
            {"floor": "Second Floor", "progress": 45, "status": "STABLE"}
        ]
        progress["zones_status"] = {
            "zones": [
                {"id": "Z1", "name": "Zone A - North Wing", "completion": 75},
                {"id": "Z2", "name": "Zone B - South Wing", "completion": 30}
            ]
        }

        return {
            "site_health": progress.get("site_health"),
            "progress": progress,
            "timeline": sequencing.get("sequenced_tasks"),
            "dependencies": sequencing.get("workflow_graph", {}).get("edges"),
            "contractors": workforce.get("coordination"),
            "materials": logistics.get("optimized_deliveries"),
            "logistics": logistics.get("storage_analysis"),
            "recovery_plans": progress.get("suggested_recovery_plans"),
            "traces": [trace.model_dump()],
            "recommendations": optimization.get("master_advice", []),
            "alerts": [
                {"id": "AL1", "severity": RiskLevel.HIGH, "message": "Concrete curing delayed in Zone B due to moisture.", "timestamp": datetime.now().isoformat()}
            ]
        }
