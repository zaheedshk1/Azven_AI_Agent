from typing import List, Dict, Any
from src.planning.multifloor.models.evacuation_model import EvacuationModel, EgressPath
from src.planning.multifloor.models.floor_model import TowerModel

class EvacuationEngine:
    """
    Validates vertical evacuation continuity and stair compliance.
    """
    
    def analyze_evacuation(self, tower: TowerModel, stairs: List[Dict[str, Any]]) -> EvacuationModel:
        paths = []
        bottlenecks = []
        
        levels = sorted([f.level for f in tower.floors])
        max_level = max(levels) if levels else 0
        min_level = min(levels) if levels else 0
        
        for s in stairs:
            start = s.get("starting_floor", 0)
            end = s.get("ending_floor", 0)
            width = s.get("width", 1000)
            
            is_continuous = (start == max_level and end == min_level)
            violations = []
            
            if width < 1200:
                violations.append("Stair width below NBC emergency minimum (1200mm).")
                
            if not is_continuous:
                violations.append(f"Stair {s.get('id')} is not continuous from top floor to ground.")
                bottlenecks.append(f"Discontinuous egress path at floor {min(start, end)}")

            paths.append(EgressPath(
                id=s.get("id", "Unknown"),
                starting_floor=start,
                ending_floor=end,
                is_continuous=is_continuous,
                width=width,
                violations=violations
            ))
            
        readiness = sum(1 for p in paths if p.is_continuous) / len(paths) if paths else 0.0
        
        return EvacuationModel(
            paths=paths,
            readiness_score=round(readiness, 2),
            bottlenecks=bottlenecks,
            is_fully_compliant=readiness == 1.0 and len(bottlenecks) == 0
        )
