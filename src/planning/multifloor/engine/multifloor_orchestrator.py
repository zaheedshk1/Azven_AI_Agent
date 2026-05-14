from typing import List, Dict, Any
from src.planning.multifloor.models.floor_model import TowerModel, Floor, RoomRef
from src.planning.multifloor.models.multifloor_score_model import MultiFloorScoreModel
from src.planning.multifloor.engine.elevator_engine import ElevatorEngine
from src.planning.multifloor.engine.evacuation_engine import EvacuationEngine
from src.planning.multifloor.engine.vertical_zoning_engine import VerticalZoningEngine

class MultiFloorOrchestrator:
    """
    Orchestrates all vertical planning and multi-floor analysis.
    """
    
    def __init__(self):
        self.elevator_engine = ElevatorEngine()
        self.evacuation_engine = EvacuationEngine()
        self.zoning_engine = VerticalZoningEngine()

    def analyze_tower(self, data: Dict[str, Any]) -> Dict[str, Any]:
        # 1. Parse Tower
        floors = []
        total_occ = 0
        for f in data.get("floors", []):
            rooms = [RoomRef(**r) for r in f.get("rooms", [])]
            total_occ += sum(r.occupancy for r in rooms)
            floor_kwargs = {"level": f.get("level", 0), "rooms": rooms}
            if f.get("floor_id"): floor_kwargs["floor_id"] = f.get("floor_id")
            if f.get("name"): floor_kwargs["name"] = f.get("name")
            if f.get("zone_type"): floor_kwargs["zone_type"] = f.get("zone_type")
            if f.get("area"): floor_kwargs["area"] = f.get("area")
            if f.get("stair_ids"): floor_kwargs["stair_ids"] = f.get("stair_ids")
            if f.get("elevator_ids"): floor_kwargs["elevator_ids"] = f.get("elevator_ids")
            
            floors.append(Floor(**floor_kwargs))
            
        tower = TowerModel(
            tower_id=data.get("tower_id", "T1"),
            floors=floors,
            total_height=data.get("total_height", 0.0)
        )
        
        # 2. Run Analyses
        elev_res = self.elevator_engine.analyze_elevators(data.get("elevators", []), total_occ)
        evac_res = self.evacuation_engine.analyze_evacuation(tower, data.get("stairs", []))
        zone_res = self.zoning_engine.analyze_zoning(tower)
        
        # 3. Aggregate Score
        overall = (elev_res.adequacy_ratio + evac_res.readiness_score + zone_res["score"]) / 3.0
        
        recs = []
        if not elev_res.is_adequate: recs.extend(elev_res.violations)
        if not evac_res.is_fully_compliant: recs.extend(evac_res.bottlenecks)
        
        score = MultiFloorScoreModel(
            vertical_circulation_score=elev_res.adequacy_ratio,
            evacuation_readiness_score=evac_res.readiness_score,
            accessibility_score=1.0 if elev_res.is_adequate else 0.7,
            tower_efficiency_score=0.85, # Heuristic
            multifloor_intelligence_score=round(overall, 2),
            overall_score=round(overall, 2),
            recommendations=recs
        )
        
        return {
            "tower_id": tower.tower_id,
            "analysis": {
                "elevators": elev_res.model_dump(),
                "evacuation": evac_res.model_dump(),
                "zoning": zone_res
            },
            "score": score.model_dump()
        }
