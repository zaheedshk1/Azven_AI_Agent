from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

class ScenarioModel(BaseModel):
    scenario_id: str
    name: str
    description: str
    parameters: Dict[str, Any] = Field(default_factory=dict)

class SimulationScoreModel(BaseModel):
    overall_score: float
    safety_score: float
    efficiency_score: float
    accessibility_score: float
    risk_level: str # LOW, MEDIUM, HIGH, CRITICAL

class OccupancyScenarioModel(BaseModel):
    base_occupancy: int
    projected_growth: float # e.g., 0.4 for 40%
    peak_demand: float
    exit_capacity_ratio: float

class EvacuationScenarioModel(BaseModel):
    total_occupants: int
    blocked_exits: List[str]
    stair_status: Dict[str, bool]
    refuge_floor_dependency: bool

class CirculationScenarioModel(BaseModel):
    peak_visitor_load: int
    service_load_ratio: float
    vertical_load_ratio: float # Lift demand

class RiskModel(BaseModel):
    safety_risk: float
    evacuation_risk: float
    circulation_instability: float
    zoning_conflict_score: float
    accessibility_risk: float
