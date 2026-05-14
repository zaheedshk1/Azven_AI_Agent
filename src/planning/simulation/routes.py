from fastapi import APIRouter, HTTPException
from typing import Any, Dict
from .engine.simulation_orchestrator import SimulationOrchestrator

router = APIRouter(prefix="/simulation", tags=["Planning Simulation"])
orchestrator = SimulationOrchestrator()

@router.post("/full")
async def run_full_simulation(data: Dict[str, Any]):
    """Run all planning simulations."""
    try:
        return orchestrator.run_full_simulation(data)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/occupancy")
async def simulate_occupancy(data: Dict[str, Any]):
    """Occupancy stress simulation."""
    return orchestrator.occupancy.simulate(data)

@router.post("/evacuation")
async def simulate_evacuation(data: Dict[str, Any]):
    """Emergency evacuation simulation."""
    return orchestrator.evacuation.simulate(data)

@router.post("/circulation")
async def simulate_circulation(data: Dict[str, Any]):
    """Circulation load simulation."""
    return orchestrator.circulation.simulate(data)

@router.post("/zoning")
async def simulate_zoning(data: Dict[str, Any]):
    """Zoning modification simulation."""
    return orchestrator.zoning.simulate(data)

@router.post("/accessibility")
async def simulate_accessibility(data: Dict[str, Any]):
    """Accessibility impact simulation."""
    return orchestrator.accessibility.simulate(data)

@router.post("/compare")
async def compare_scenarios(data: Dict[str, Any]):
    """Compare baseline vs modified scenarios."""
    baseline = data.get("baseline", {})
    modified = data.get("modified", {})
    return orchestrator.comparison.compare(baseline, modified)

@router.get("/risk")
async def get_simulation_risk(data: Dict[str, Any]):
    """Calculate risk scores for provided simulation results."""
    return orchestrator.risk.calculate_risk(data).dict()
