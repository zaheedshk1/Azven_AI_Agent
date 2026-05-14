from typing import Dict, Any, List
from src.client_ai.coordination.models.coordination_models import (
    UnifiedDesignIntent, DesignIntentType, IntentModel, CoordinationTraceType
)
from src.client_ai.coordination.traces.trace_manager import trace_manager

class UnifiedDesignIntentEngine:
    """
    Maintains a single canonical design intent model.
    Unifies spatial, emotional, financial, aesthetic, functional, family, and wellness intents.
    """
    def __init__(self):
        self.intents: Dict[str, UnifiedDesignIntent] = {}

    def update_intent(self, session_id: str, reasoning: Any) -> UnifiedDesignIntent:
        """
        Updates the unified design intent based on the latest shared reasoning.
        """
        intent_models = self._build_intent_models(reasoning)
        
        unified = UnifiedDesignIntent(
            client_id=reasoning.client_id,
            intents=intent_models,
            global_score=self._calculate_global_score(intent_models),
            conflicts=self._detect_intent_conflicts(intent_models)
        )
        
        self.intents[session_id] = unified
        
        trace_manager.create_trace(
            session_id=session_id,
            trace_type=CoordinationTraceType.INTENT_EVOLUTION,
            description="Updating unified design intent",
            involved_agents=["All"],
            impacted_components=[it.value for it in DesignIntentType],
            logic_chain=["Aggregating all intent dimensions into a canonical model.", "Recalculating global alignment score."]
        )
        
        return unified

    def _build_intent_models(self, reasoning: Any) -> Dict[DesignIntentType, IntentModel]:
        models = {}
        
        # Spatial Intent
        models[DesignIntentType.SPATIAL] = IntentModel(
            type=DesignIntentType.SPATIAL,
            goals=reasoning.circulation_expectations,
            constraints=reasoning.privacy_requirements,
            priority=reasoning.priority_map.get("privacy", 0.5),
            confidence=0.85,
            reasoning=["Inferred from activity mapping and privacy preferences."]
        )
        
        # Financial Intent
        models[DesignIntentType.FINANCIAL] = IntentModel(
            type=DesignIntentType.FINANCIAL,
            goals=[f"Adhere to {reasoning.budget_constraints['tier']} tier"],
            constraints=[f"Realism score: {reasoning.budget_constraints['realism_score']}"],
            priority=0.8,
            confidence=0.9,
            reasoning=["Based on budget segmentation and cost expectation analysis."]
        )
        
        # Emotional Intent
        models[DesignIntentType.EMOTIONAL] = IntentModel(
            type=DesignIntentType.EMOTIONAL,
            goals=[reasoning.emotional_intent_summary],
            constraints=[],
            priority=0.7,
            confidence=0.8,
            reasoning=["Inferred from mood interpretation engine."]
        )
        
        # Wellness Intent
        models[DesignIntentType.WELLNESS] = IntentModel(
            type=DesignIntentType.WELLNESS,
            goals=reasoning.wellness_goals,
            constraints=[],
            priority=reasoning.priority_map.get("wellness", 0.5),
            confidence=0.75,
            reasoning=["Based on wellness preference logic."]
        )

        return models

    def _calculate_global_score(self, models: Dict[DesignIntentType, IntentModel]) -> float:
        if not models:
            return 0.0
        return sum(m.confidence * m.priority for m in models.values()) / len(models)

    def _detect_intent_conflicts(self, models: Dict[DesignIntentType, IntentModel]) -> List[str]:
        conflicts = []
        # Simple heuristic conflicts
        if DesignIntentType.FINANCIAL in models and DesignIntentType.SPATIAL in models:
            if models[DesignIntentType.FINANCIAL].priority > 0.8 and len(models[DesignIntentType.SPATIAL].goals) > 5:
                 conflicts.append("High financial priority may conflict with extensive spatial requirements.")
        return conflicts
