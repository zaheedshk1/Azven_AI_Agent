from typing import List, Dict, Any
from src.interior_ai.coordination.coordination_models import SharedReasoning, ReasoningTrace

class SharedReasoningEngine:
    """
    Centralized engine for merging reasoning from multiple agents into a unified pipeline.
    """
    def __init__(self):
        self._current_reasoning = SharedReasoning()

    def add_trace(self, channel: str, trace: ReasoningTrace):
        """Adds a reasoning trace to a specific channel."""
        if channel == "geometry":
            self._current_reasoning.geometry_reasoning.append(trace)
        elif channel == "compliance":
            self._current_reasoning.compliance_reasoning.append(trace)
        elif channel == "interior":
            self._current_reasoning.interior_reasoning.append(trace)
        elif channel == "boq":
            self._current_reasoning.boq_reasoning.append(trace)
        elif channel == "spatial":
            self._current_reasoning.spatial_reasoning.append(trace)
        else:
            self._current_reasoning.final_reasoning.append(trace)

    def merge_reasoning(self) -> SharedReasoning:
        """Returns the aggregated shared reasoning."""
        return self._current_reasoning

    def clear(self):
        """Resets the shared reasoning state."""
        self._current_reasoning = SharedReasoning()

    def generate_summary(self) -> Dict[str, Any]:
        """Generates a summary of all reasoning traces."""
        return {
            "geometry": len(self._current_reasoning.geometry_reasoning),
            "compliance": len(self._current_reasoning.compliance_reasoning),
            "interior": len(self._current_reasoning.interior_reasoning),
            "boq": len(self._current_reasoning.boq_reasoning),
            "spatial": len(self._current_reasoning.spatial_reasoning),
            "total_steps": (
                len(self._current_reasoning.geometry_reasoning) +
                len(self._current_reasoning.compliance_reasoning) +
                len(self._current_reasoning.interior_reasoning) +
                len(self._current_reasoning.boq_reasoning) +
                len(self._current_reasoning.spatial_reasoning) +
                len(self._current_reasoning.final_reasoning)
            )
        }
