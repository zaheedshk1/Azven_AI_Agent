from typing import List, Dict, Any
import uuid
from ..models.collaboration_models import AgentExecutionTrace, AgentMessage

class AgentTraceEngine:
    """
    Maintains traceability of agent collaboration workflows.
    """
    def __init__(self):
        self._traces: Dict[str, AgentExecutionTrace] = {}

    def start_trace(self, agents_involved: List[str]) -> str:
        trace_id = str(uuid.uuid4())
        self._traces[trace_id] = AgentExecutionTrace(
            trace_id=trace_id,
            steps=[],
            agents_involved=agents_involved,
            messages_exchanged=[]
        )
        return trace_id

    def add_step(self, trace_id: str, agent_id: str, action: str, details: Dict[str, Any]):
        if trace_id in self._traces:
            self._traces[trace_id].steps.append({
                "agent_id": agent_id,
                "action": action,
                "details": details
            })

    def add_message(self, trace_id: str, message: AgentMessage):
        if trace_id in self._traces:
            self._traces[trace_id].messages_exchanged.append(message)

    def finalize_trace(self, trace_id: str, final_result: Any) -> AgentExecutionTrace:
        if trace_id in self._traces:
            self._traces[trace_id].final_result = final_result
            return self._traces[trace_id]
        return None
