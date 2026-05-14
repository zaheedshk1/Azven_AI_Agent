from typing import Dict, Any
from ..models.collaboration_models import AgentMessage

class AgentMessageProtocol:
    """
    Standardizes communication between agents using structured messages.
    """
    @staticmethod
    def create_message(source: str, target: str, msg_type: str, payload: Dict[str, Any]) -> AgentMessage:
        return AgentMessage(
            source_agent=source,
            target_agent=target,
            message_type=msg_type,
            payload=payload
        )

    @staticmethod
    def validate_message(message: AgentMessage) -> bool:
        # Simplified validation for deterministic flows
        return bool(message.source_agent and message.target_agent and message.message_type)
