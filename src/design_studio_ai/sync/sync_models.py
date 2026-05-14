from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional, Union
from datetime import datetime
from enum import Enum

class SyncUpdateType(str, Enum):
    INCREMENTAL = "INCREMENTAL"
    FULL = "FULL"
    TOPOLOGY_ONLY = "TOPOLOGY_ONLY"
    CONFLICT_RESOLVE = "CONFLICT_RESOLVE"

class GeometryDelta(BaseModel):
    """Represents a change in geometry (e.g., a wall moved, added, or deleted)."""
    element_id: str
    element_type: str  # WALL, OPENING, ROOM
    action: str  # ADD, MODIFY, DELETE
    new_data: Optional[Any] = None
    old_data: Optional[Any] = None

class SyncUpdate(BaseModel):
    session_id: str
    update_id: str = Field(default_factory=lambda: str(datetime.now().timestamp()))
    version: int
    update_type: SyncUpdateType
    deltas: List[GeometryDelta] = Field(default_factory=list)
    full_geometry: Optional[Dict[str, Any]] = None
    timestamp: datetime = Field(default_factory=datetime.now)

class SyncConflict(BaseModel):
    session_id: str
    conflict_type: str  # OVERLAP, STALE_VERSION, INVALID_TOPOLOGY
    message: str
    conflicting_elements: List[str]
    resolution_suggestion: str
    timestamp: datetime = Field(default_factory=datetime.now)

class SyncStatus(BaseModel):
    session_id: str
    current_version: int
    last_sync_time: datetime
    is_synchronized: bool
    pending_events_count: int
