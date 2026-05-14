from typing import Dict, Any, List
from ..models.collaboration_models import AgentMemory

class AgentMemoryBus:
    """
    Shared memory exchange for agents to share structured intelligence.
    """
    def __init__(self):
        self._memory: Dict[str, AgentMemory] = {}

    def push(self, key: str, value: Any, source_agent: str):
        self._memory[key] = AgentMemory(
            key=key,
            value=value,
            source_agent=source_agent
        )

    def pull(self, key: str) -> Any:
        memory = self._memory.get(key)
        return memory.value if memory else None

    def list_keys(self) -> List[str]:
        return list(self._memory.keys())

    def get_all(self) -> Dict[str, Any]:
        return {k: v.value for k, v in self._memory.items()}

    def clear(self):
        self._memory.clear()
