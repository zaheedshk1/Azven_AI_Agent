import os
import shutil
from fastapi import APIRouter, UploadFile, File, HTTPException
from .engine.ingestion_orchestrator import IngestionOrchestrator
from .models.ingestion_models import IngestionJob, ExtractionStatus

router = APIRouter(prefix="/ingestion", tags=["Data Ingestion Layer"])
orchestrator = IngestionOrchestrator()

UPLOAD_DIR = "data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload", response_model=IngestionJob)
async def upload_architectural_file(file: UploadFile = File(...)):
    """
    Upload an architectural file (IFC, DXF, PDF, Image) for symbolic ingestion.
    """
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    
    try:
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
            
        # Start ingestion process
        job = orchestrator.start_ingestion(file_path)
        return job
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/status/{job_id}", response_model=IngestionJob)
async def get_ingestion_status(job_id: str):
    """
    Check the status of a specific ingestion job.
    """
    job = orchestrator.jobs.get(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Ingestion job not found")
    return job

@router.get("/history")
async def list_ingestion_history():
    """
    List all recent ingestion jobs.
    """
    return list(orchestrator.jobs.values())
