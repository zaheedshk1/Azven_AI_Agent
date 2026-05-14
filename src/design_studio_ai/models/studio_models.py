from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime

class StudioSession(BaseModel):
    session_id: str
    project_id: str
    user_id: str
    start_time: datetime = Field(default_factory=datetime.now)
    last_update: datetime = Field(default_factory=datetime.now)
    status: str = "ACTIVE" # ACTIVE, PAUSED, CLOSED
    metadata: Dict[str, Any] = Field(default_factory=dict)

class DesignEvent(BaseModel):
    event_id: str = Field(default_factory=lambda: str(datetime.now().timestamp()))
    session_id: str
    event_type: str # WALL_MOVE, ROOM_EDIT, OPENING_UPDATE, etc.
    payload: Dict[str, Any]
    timestamp: datetime = Field(default_factory=datetime.now)
    origin: str = "USER" # USER, AI

class SymbolicState(BaseModel):
    session_id: str
    geometry: Dict[str, Any] # Symbolic geometry data
    topology: List[Dict[str, Any]] # Adjacency graph data
    version: int = 0
    last_modified: datetime = Field(default_factory=datetime.now)

class OperationTrace(BaseModel):
    trace_id: str
    session_id: str
    operation: str
    input_state: Dict[str, Any]
    output_state: Dict[str, Any]
    timestamp: datetime = Field(default_factory=datetime.now)
    duration_ms: float
