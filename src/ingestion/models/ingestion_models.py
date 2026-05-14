from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime
from enum import Enum

class FileType(str, Enum):
    IFC = "ifc"
    DXF = "dxf"
    PDF = "pdf"
    IMAGE = "image"
    JSON = "json"

class ExtractionStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

class RawEntity(BaseModel):
    """Raw data extracted from a file before coordinate normalization."""
    original_id: str
    type: str
    properties: Dict[str, Any] = Field(default_factory=dict)
    geometry_data: Dict[str, Any] = Field(default_factory=dict) # Raw coords, layers, etc.
    source_layer: Optional[str] = None
    confidence: float = 1.0

class IngestionMetadata(BaseModel):
    file_name: str
    file_type: FileType
    file_size_bytes: int
    upload_timestamp: datetime = Field(default_factory=datetime.now)
    coordinate_system: Optional[str] = None
    units: str = "mm"

class SymbolicExtractionReport(BaseModel):
    ingestion_id: str
    status: ExtractionStatus
    metadata: IngestionMetadata
    entities_extracted: int
    rooms_detected: int
    walls_detected: int
    openings_detected: int
    normalization_factor: float = 1.0
    reasoning_traces: List[str] = Field(default_factory=list)
    errors: List[str] = Field(default_factory=list)

class IngestionJob(BaseModel):
    job_id: str
    status: ExtractionStatus
    created_at: datetime = Field(default_factory=datetime.now)
    completed_at: Optional[datetime] = None
    report: Optional[SymbolicExtractionReport] = None
    output_graph_id: Optional[str] = None
