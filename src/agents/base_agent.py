from abc import ABC, abstractmethod
from typing import Any, Dict

class BaseAgent(ABC):
    """
    Abstract base class for all agents in the multi-agent architecture.
    """
    
    @abstractmethod
    def execute(self, payload: Dict[str, Any]) -> Any:
        """
        Executes the agent's core responsibility.
        
        :param payload: Data required for the task.
        :return: Result of the execution.
        """
        pass
