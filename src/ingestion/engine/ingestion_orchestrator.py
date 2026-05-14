import os
import uuid
from typing import Dict, Any, Optional
from ..models.ingestion_models import (
    IngestionJob, ExtractionStatus, FileType, 
    SymbolicExtractionReport, IngestionMetadata
)
from ..parsers.ifc_parser import IFCParser
from ..parsers.dxf_parser import DXFParser
from ..parsers.visual_parser import VisualParser
from .symbolic_converter import SymbolicConverter

class IngestionOrchestrator:
    """
    Manages the full lifecycle of a file ingestion job.
    """
    def __init__(self):
        self.parsers = {
            FileType.IFC: IFCParser(),
            FileType.DXF: DXFParser(),
            FileType.PDF: VisualParser(),
            FileType.IMAGE: VisualParser()
        }
        self.converter = SymbolicConverter()
        self.jobs: Dict[str, IngestionJob] = {}

    def start_ingestion(self, file_path: str) -> IngestionJob:
        job_id = str(uuid.uuid4())
        ext = os.path.splitext(file_path)[1].lower()
        file_type = self._get_file_type(ext)
        
        job = IngestionJob(
            job_id=job_id,
            status=ExtractionStatus.PROCESSING
        )
        self.jobs[job_id] = job
        
        try:
            # 1. Select Parser
            parser = self.parsers.get(file_type)
            if not parser:
                raise ValueError(f"No parser available for {file_type}")
            
            # 2. Extract Metadata
            metadata = parser.get_metadata(file_path)
            
            # 3. Parse Raw Entities
            raw_entities = parser.parse(file_path)
            
            # 4. Convert to Symbolic Building Graph
            project, traces = self.converter.convert(raw_entities, metadata)
            
            # 5. Generate Report
            report = SymbolicExtractionReport(
                ingestion_id=job_id,
                status=ExtractionStatus.COMPLETED,
                metadata=metadata,
                entities_extracted=len(raw_entities),
                rooms_detected=len([e for e in project.entities if e.ifc_type == "IfcSpace"]),
                walls_detected=len([e for e in project.entities if e.ifc_type == "IfcWall"]),
                openings_detected=len([e for e in project.entities if e.ifc_type in ["IfcDoor", "IfcWindow"]]),
                reasoning_traces=traces
            )
            
            job.status = ExtractionStatus.COMPLETED
            job.report = report
            # In a real system, we'd save 'project' to a DB/GraphStore
            job.output_graph_id = project.project_id
            
        except Exception as e:
            job.status = ExtractionStatus.FAILED
            job.report = self._create_failed_report(job_id, file_path, file_type, str(e))
            
        return job

    def _get_file_type(self, ext: str) -> FileType:
        if ext == '.ifc': return FileType.IFC
        if ext == '.dxf': return FileType.DXF
        if ext == '.pdf': return FileType.PDF
        if ext in ['.png', '.jpg', '.jpeg', '.bmp']: return FileType.IMAGE
        return FileType.JSON

    def _create_failed_report(self, job_id, path, ftype, error) -> SymbolicExtractionReport:
        return SymbolicExtractionReport(
            ingestion_id=job_id,
            status=ExtractionStatus.FAILED,
            metadata=IngestionMetadata(
                file_name=os.path.basename(path),
                file_type=ftype,
                file_size_bytes=os.path.getsize(path) if os.path.exists(path) else 0
            ),
            entities_extracted=0,
            rooms_detected=0,
            walls_detected=0,
            openings_detected=0,
            errors=[error]
        )
