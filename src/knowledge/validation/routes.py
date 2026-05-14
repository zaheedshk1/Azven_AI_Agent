from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from src.knowledge.validation.engine.integrity_engine import IntegrityEngine

router = APIRouter(prefix="/knowledge", tags=["Knowledge Validation"])
engine = IntegrityEngine()

@router.get("/validate")
async def validate_knowledge():
    """Performs a full validation scan of the knowledge base."""
    try:
        report = engine.validate_knowledge_base()
        return {"status": "success", "report": report}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/conflicts")
async def get_conflicts():
    """Returns detected rule conflicts and their resolutions."""
    try:
        report = engine.validate_knowledge_base()
        return {"status": "success", "conflicts": report.details.get("conflicts", [])}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/duplicates")
async def get_duplicates():
    """Returns detected duplicate entries."""
    try:
        report = engine.validate_knowledge_base()
        duplicates = [i for i in report.details.get("issues", []) if i.get("issue_type") == "DUPLICATE"]
        return {"status": "success", "duplicates": duplicates}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/integrity")
async def get_integrity_score():
    """Returns the current integrity score and certification status."""
    try:
        report = engine.validate_knowledge_base()
        return {
            "status": "success", 
            "integrity_score": report.integrity_score,
            "certified": report.certified,
            "validated_rules": report.validated_rules_count
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
