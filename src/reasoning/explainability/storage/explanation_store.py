from typing import Dict, List, Any, Optional
from src.reasoning.explainability.models.explanation_model import ExplanationModel
from src.reasoning.explainability.models.trace_model import TraceModel

class ExplanationStore:
    """
    In-memory storage for explanations and traces.
    In production, this would use a database (e.g., SQLite or MongoDB).
    """
    def __init__(self):
        self.explanations: Dict[str, ExplanationModel] = {}
        self.traces: Dict[str, TraceModel] = {}

    def save_explanation(self, explanation: ExplanationModel):
        self.explanations[explanation.explanation_id] = explanation

    def get_explanation(self, explanation_id: str) -> Optional[ExplanationModel]:
        return self.explanations.get(explanation_id)

    def save_trace(self, trace: TraceModel):
        self.traces[trace.trace_id] = trace

    def get_trace(self, trace_id: str) -> Optional[TraceModel]:
        return self.traces.get(trace_id)
