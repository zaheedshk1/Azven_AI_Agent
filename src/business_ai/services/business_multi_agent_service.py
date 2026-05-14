from typing import List, Dict, Any, Optional
from src.business_ai.semantics.business_coordination_engines import (
    BusinessAgentOrchestrator, CrossAgentBusinessConsensusEngine,
    BusinessRecommendationSynchronizationEngine, ProposalBOQCoordinationEngine,
    CRMExecutionBridgeEngine, PortfolioRecommendationEngine,
    ClientBehaviorAdaptationEngine, RealtimeBusinessOrchestrationEngine,
    BusinessConflictResolutionEngine, ExecutiveBusinessReasoningEngine,
    BusinessTraceFederationEngine, UnifiedBusinessCoordinationLayer,
    MultiAgentBusinessEventRouter, CrossAgentRevenueOptimizationEngine,
    BusinessDecisionConsensusEngine
)
from src.business_ai.models.business_models import BusinessConflict

class BusinessMultiAgentService:
    def __init__(self):
        self.orchestrator = BusinessAgentOrchestrator()
        self.consensus_engine = CrossAgentBusinessConsensusEngine()
        self.sync_engine = BusinessRecommendationSynchronizationEngine()
        self.proposal_boq_engine = ProposalBOQCoordinationEngine()
        self.crm_bridge = CRMExecutionBridgeEngine()
        self.portfolio_rec = PortfolioRecommendationEngine()
        self.client_adaptation = ClientBehaviorAdaptationEngine()
        self.realtime_orch = RealtimeBusinessOrchestrationEngine()
        self.conflict_resolver = BusinessConflictResolutionEngine()
        self.exec_reasoning = ExecutiveBusinessReasoningEngine()
        self.trace_federation = BusinessTraceFederationEngine()
        self.unified_layer = UnifiedBusinessCoordinationLayer()
        self.event_router = MultiAgentBusinessEventRouter()
        self.revenue_opt = CrossAgentRevenueOptimizationEngine()
        self.decision_consensus = BusinessDecisionConsensusEngine()

    def orchestrate_business(self, session_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        return self.unified_layer.coordinate_all(session_id, data)

    def resolve_business_conflicts(self, conflicts: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        business_conflicts = [BusinessConflict(**c) for c in conflicts]
        resolved = self.conflict_resolver.resolve_conflicts(business_conflicts)
        return [r.model_dump() for r in resolved]

    def optimize_revenue(self, current_state: Dict[str, Any]) -> Dict[str, Any]:
        return self.revenue_opt.optimize_revenue(current_state).model_dump()

    def sync_recommendations(self, recommendations: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        return self.sync_engine.sync_recommendations(recommendations)

    def get_federated_traces(self, traces: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        return self.trace_federation.federate_traces(traces)

    def get_executive_reasoning(self, decisions: List[Dict[str, Any]]) -> Dict[str, Any]:
        return self.exec_reasoning.generate_executive_reasoning(decisions).model_dump()

    def adapt_to_client(self, client_id: str, behavior: Dict[str, Any]) -> Dict[str, Any]:
        return self.client_adaptation.adapt_to_behavior(client_id, behavior)

    def reach_consensus(self, agents: List[str], topic: str) -> Dict[str, Any]:
        return self.decision_consensus.reach_consensus(agents, topic)
