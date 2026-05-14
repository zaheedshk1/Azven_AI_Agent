from typing import List, Dict, Any, Optional
import uuid
from src.client_ai.coordination.models.coordination_models import CoordinationTrace, CoordinationTraceType

class CoordinationTraceManager:
    """
    Manages coordination traces for transparency and debugging.
    """
    def __init__(self):
        self.traces: Dict[str, CoordinationTrace] = {}

    def create_trace(self, 
                     session_id: str, 
                     trace_type: CoordinationTraceType, 
                     description: str,
                     involved_agents: List[str],
                     impacted_components: List[str],
                     logic_chain: List[str],
                     metadata: Dict[str, Any] = None) -> CoordinationTrace:
        trace_id = f"COORD_{uuid.uuid4().hex[:8]}"
        trace = CoordinationTrace(
            id=trace_id,
            type=trace_type,
            session_id=session_id,
            description=description,
            involved_agents=involved_agents,
            impacted_components=impacted_components,
            logic_chain=logic_chain,
            metadata=metadata or {}
        )
        self.traces[trace_id] = trace
        return trace

    def get_trace(self, trace_id: str) -> Optional[CoordinationTrace]:
        return self.traces.get(trace_id)

    def get_session_traces(self, session_id: str) -> List[CoordinationTrace]:
        return [t for t in self.traces.values() if t.session_id == session_id]

# Global singleton
trace_manager = CoordinationTraceManager()
