from typing import List, Callable, Dict, Any
from ..models.studio_models import DesignEvent

class DesignEventBus:
    """
    Central event bus for Design Studio events.
    Handles routing of events to listeners (e.g., sync bridge, AI agents).
    """
    def __init__(self):
        self.subscribers: Dict[str, List[Callable]] = {}

    def subscribe(self, event_type: str, callback: Callable):
        if event_type not in self.subscribers:
            self.subscribers[event_type] = []
        self.subscribers[event_type].append(callback)

    def publish(self, event: DesignEvent):
        # Notify general subscribers
        if "*" in self.subscribers:
            for callback in self.subscribers["*"]:
                callback(event)
        
        # Notify type-specific subscribers
        if event.event_type in self.subscribers:
            for callback in self.subscribers[event.event_type]:
                callback(event)

    def clear_subscribers(self):
        self.subscribers = {}
