from typing import Dict, Any, List
from src.client_ai.coordination.services.reasoning_engine import SharedClientReasoningEngine
from src.client_ai.coordination.propagation.propagation_engine import RequirementPropagationEngine
from src.client_ai.coordination.synchronization.sync_engine import PreferenceSynchronizationEngine
from src.client_ai.coordination.optimization.optimization_engine import ClientDrivenOptimizationEngine
from src.client_ai.coordination.services.intent_engine import UnifiedDesignIntentEngine
from src.client_ai.coordination.services.conflict_resolver import ClientAgentConflictResolver
from src.client_ai.coordination.traces.trace_manager import trace_manager

class ClientMultiAgentOrchestrator:
    """
    Central orchestrator for Phase 25.10 Client Multi-Agent Coordination.
    Coordinates reasoning, propagation, synchronization, optimization, and conflict resolution.
    """
    def __init__(self):
        self.reasoning_engine = SharedClientReasoningEngine()
        self.propagation_engine = RequirementPropagationEngine()
        self.sync_engine = PreferenceSynchronizationEngine()
        self.optimization_engine = ClientDrivenOptimizationEngine()
        self.intent_engine = UnifiedDesignIntentEngine()
        self.conflict_resolver = ClientAgentConflictResolver()

    def coordinate_onboarding_update(self, session_id: str, questionnaire_answers: Dict[str, Any]) -> Dict[str, Any]:
        """
        Full coordination cycle triggered after questionnaire updates.
        """
        # 1. Generate Shared Reasoning
        reasoning = self.reasoning_engine.generate_shared_reasoning(questionnaire_answers)
        
        # 2. Update Unified Design Intent
        intent = self.intent_engine.update_intent(session_id, reasoning)
        
        # 3. Resolve Inter-Agent Conflicts
        conflicts = self.conflict_resolver.resolve_conflicts(session_id, reasoning)
        
        # 4. Sync Preferences
        sync_status = self.sync_engine.sync_preferences(session_id, questionnaire_answers.get("preferences", {}))
        
        # 5. Propagate Changes
        propagations = self.propagation_engine.get_initial_propagation(session_id, reasoning.model_dump())
        
        # 6. Trigger Optimization
        optimization = self.optimization_engine.trigger_optimization_cycle(session_id, reasoning)
        
        return {
            "session_id": session_id,
            "reasoning": reasoning.model_dump(),
            "intent": intent.model_dump(),
            "conflicts": [c.model_dump() for c in conflicts],
            "sync_status": sync_status,
            "propagations": propagations,
            "optimization": optimization,
            "traces": [t.model_dump() for t in trace_manager.get_session_traces(session_id)]
        }

    def get_coordination_state(self, session_id: str) -> Dict[str, Any]:
        """Retrieves the current coordinated design state."""
        return {
            "intent": self.intent_engine.intents.get(session_id),
            "conflicts": self.conflict_resolver.conflicts.get(session_id, []),
            "preferences": self.sync_engine.get_canonical_preferences(session_id),
            "traces": [t.model_dump() for t in trace_manager.get_session_traces(session_id)]
        }

# Global singleton
client_coordination_orchestrator = ClientMultiAgentOrchestrator()
