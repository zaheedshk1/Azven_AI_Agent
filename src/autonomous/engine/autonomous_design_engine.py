import uuid
from typing import Dict, Any, List
from .autonomous_planning_engine import AutonomousPlanningEngine
from .unified_reasoning_engine import UnifiedReasoningEngine
from .autonomous_optimization_engine import AutonomousOptimizationEngine
from .autonomous_coordination_engine import AutonomousCoordinationEngine
from .autonomous_recovery_engine import AutonomousRecoveryEngine
from .autonomous_memory_engine import AutonomousMemoryEngine
from .architecture_decision_engine import ArchitectureDecisionEngine
from src.autonomous.models.autonomous_models import UnifiedIntelligenceResult, DesignRecommendation, AutonomousRisk

class AutonomousDesignEngine:
    """
    Final integrated engine for Fully Autonomous Design Intelligence.
    """
    def __init__(self):
        self.planning_engine = AutonomousPlanningEngine()
        self.reasoning_engine = UnifiedReasoningEngine()
        self.optimization_engine = AutonomousOptimizationEngine()
        self.coordination_engine = AutonomousCoordinationEngine()
        self.recovery_engine = AutonomousRecoveryEngine()
        self.memory_engine = AutonomousMemoryEngine()
        self.decision_engine = ArchitectureDecisionEngine()

    def analyze_project(self, project_id: str, context: Dict[str, Any]) -> UnifiedIntelligenceResult:
        # 1. Autonomous Planning
        plan = self.planning_engine.create_execution_plan("FULL_ANALYSIS", context)
        
        # 2. Simulated Multi-Agent Execution (Mocking actual agent calls for integration test)
        # In a real system, we'd iterate through plan['execution_order'] and call agents
        mock_domain_results = {
            "validation": {"verdict": "FAIL", "reason": "Narrow corridor"},
            "bim_cognitive": {"occupancy": {"evacuation_adequacy": "INSUFFICIENT"}},
            "cost": {"estimated_total": 15000},
            "spatial": {"corridor_efficiency": 0.75}
        }
        
        # 3. Unified Reasoning Synthesis
        synthesis = self.reasoning_engine.synthesize_intelligence(mock_domain_results)
        
        # 4. Autonomous Optimization
        optimizations = self.optimization_engine.generate_optimizations(context, ["CIRCULATION", "STACK_ALIGNMENT"])
        all_recommendations = synthesis["recommendations"] + optimizations
        
        # 5. Multi-Domain Coordination
        coordination = self.coordination_engine.coordinate_domains(mock_domain_results)
        
        # 6. Architecture Decisions
        final_decisions = self.decision_engine.make_final_decisions(all_recommendations, synthesis["risks"])
        
        # 7. Persistence
        self.memory_engine.store_result(project_id, synthesis)
        for dec in final_decisions:
            self.memory_engine.store_decision(project_id, dec.model_dump())

        # 8. Unified Output
        return UnifiedIntelligenceResult(
            project_id=project_id,
            compliance_status=mock_domain_results["validation"]["verdict"],
            critical_risks=[r.risk_type for r in synthesis["risks"]],
            recommendations=all_recommendations,
            cost_impact=synthesis["cost_impact"],
            reasoning_trace=synthesis["traces"],
            autonomous_confidence=synthesis["confidence"]
        )
