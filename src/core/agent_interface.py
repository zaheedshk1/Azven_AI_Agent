from abc import ABC, abstractmethod
from typing import List, Dict, Any
from src.core.contracts.types import VerdictResult, FinalResponse

class BaseAgent(ABC):
    @abstractmethod
    def can_handle(self, domain: str) -> bool:
        """Returns True if the agent can handle the given domain."""
        pass
    
    @abstractmethod
    def validate(self, params: Dict[str, Any]) -> FinalResponse:
        """Validates the input parameters and returns a FinalResponse."""
        pass
    
    @abstractmethod
    def get_required_fields(self) -> List[str]:
        """Returns a list of fields required by this agent."""
        pass
