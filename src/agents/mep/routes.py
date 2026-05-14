from fastapi import APIRouter, HTTPException
from typing import Any, Dict
from .agent import MEPAgent

router = APIRouter(prefix="/mep", tags=["MEP Coordination"])
mep_agent = MEPAgent()

@router.post("/analyze")
async def analyze_mep(data: Dict[str, Any]):
    """Full MEP coordination analysis."""
    try:
        return mep_agent.execute({"action": "analyze", "data": data})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/hvac")
async def analyze_hvac(data: Dict[str, Any]):
    """HVAC-specific intelligence."""
    return mep_agent.execute({"action": "hvac", "data": data})

@router.post("/plumbing")
async def analyze_plumbing(data: Dict[str, Any]):
    """Plumbing-specific intelligence."""
    return mep_agent.execute({"action": "plumbing", "data": data})

@router.post("/electrical")
async def analyze_electrical(data: Dict[str, Any]):
    """Electrical-specific intelligence."""
    return mep_agent.execute({"action": "electrical", "data": data})

@router.post("/clashes")
async def analyze_clashes(data: Dict[str, Any]):
    """MEP clash reasoning."""
    return mep_agent.execute({"action": "clashes", "data": data})

@router.get("/status")
async def get_mep_status():
    """MEP system status."""
    return {"status": "MEP Agent Active", "domain": "mep", "version": "1.0.0"}
