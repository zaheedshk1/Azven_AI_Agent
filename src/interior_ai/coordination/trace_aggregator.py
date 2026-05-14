from typing import List, Dict, Any
from src.interior_ai.coordination.coordination_models import ReasoningTrace

class TraceAggregator:
    """
    Aggregates reasoning traces from multiple agents into a unified explanation.
    """
    def aggregate_traces(self, traces: List[ReasoningTrace]) -> Dict[str, Any]:
        """
        Groups and summarizes traces for a unified explanation.
        """
        if not traces:
            return {"recommendation": "None", "agents": [], "reasoning": []}

        contributing_agents = sorted(list(set(t.agent_id for t in traces)))
        combined_reasoning = [t.logic for t in traces]
        avg_confidence = sum(t.confidence for t in traces) / len(traces) if traces else 0.0

        return {
            "agents": contributing_agents,
            "reasoning": combined_reasoning,
            "confidence": avg_confidence,
            "trace_count": len(traces)
        }

    def format_for_display(self, aggregated_trace: Dict[str, Any]) -> str:
        """Formats the aggregated trace for human-readable display."""
        agents = ", ".join(aggregated_trace["agents"])
        reasoning = "\n".join([f"- {r}" for r in aggregated_trace["reasoning"]])
        return f"Agents: {agents}\nConfidence: {aggregated_trace['confidence']:.2f}\nReasoning:\n{reasoning}"
