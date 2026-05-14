from typing import Dict, Any, List
from src.client_ai.coordination.models.coordination_models import CoordinationTraceType, OptimizationGoal
from src.client_ai.coordination.traces.trace_manager import trace_manager

class ClientDrivenOptimizationEngine:
    """
    Triggers design optimization cycles driven by client behavior and requirements.
    Coordinates between spatial, interior, and architectural agents.
    """
    def __init__(self):
        self.optimization_dimensions = [
            "comfort", "luxury", "wellness", "functionality", 
            "storage", "privacy", "openness", "social_interaction"
        ]

    def trigger_optimization_cycle(self, session_id: str, reasoning: Dict[str, Any]) -> Dict[str, Any]:
        """
        Starts an optimization cycle based on the shared reasoning layer.
        """
        goals = self._calculate_optimization_goals(reasoning)
        
        logic_chain = [
            f"Starting design optimization for {len(goals)} dimensions.",
            "Weighting targets based on client priority map.",
            f"Informing spatial agents to refine layouts for {goals[0].dimension if goals else 'design'}."
        ]
        
        trace = trace_manager.create_trace(
            session_id=session_id,
            trace_type=CoordinationTraceType.OPTIMIZATION,
            description="Triggering client-driven optimization",
            involved_agents=["Spatial", "Architectural", "Interior"],
            impacted_components=[g.dimension for g in goals],
            logic_chain=logic_chain
        )
        
        return {
            "session_id": session_id,
            "goals": [g.model_dump() for g in goals],
            "status": "OPTIMIZATION_TRIGGERED",
            "trace_id": trace.id
        }

    def _calculate_optimization_goals(self, reasoning: Any) -> List[OptimizationGoal]:
        goals = []
        priority_map = getattr(reasoning, 'priority_map', {})
        
        # Privacy Optimization
        if priority_map.get("privacy", 0) > 0.7:
            goals.append(OptimizationGoal(
                dimension="privacy",
                target_score=0.9,
                current_score=0.5,
                improvement_strategy="Increase visual buffers and acoustic separation in private zones."
            ))
            
        # Social Optimization
        if priority_map.get("social", 0) > 0.7:
            goals.append(OptimizationGoal(
                dimension="social_interaction",
                target_score=0.9,
                current_score=0.6,
                improvement_strategy="Expand public zones and optimize circulation for guest flow."
            ))
            
        # Luxury/Wellness Optimization
        if priority_map.get("wellness", 0) > 0.6:
            goals.append(OptimizationGoal(
                dimension="wellness",
                target_score=0.85,
                current_score=0.4,
                improvement_strategy="Optimize for natural light, biophilic elements, and circadian lighting."
            ))

        return goals
