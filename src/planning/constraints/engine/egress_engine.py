from typing import List, Dict, Any
from src.planning.constraints.models.egress_model import EgressResult, EgressAnalysis

class EgressEngine:
    """
    Evaluates emergency evacuation feasibility.
    """
    
    def __init__(self):
        self.standards = {
            "RESIDENTIAL": 30000, # 30m in mm
            "OFFICE": 30000,
            "ASSEMBLY": 30000,
            "MERCANTILE": 30000,
            "EDUCATIONAL": 30000
        }

    def analyze_egress(self, data: Dict[str, Any]) -> EgressResult:
        """
        Validates travel distance and exit accessibility.
        """
        building_type = data.get("building_type", "RESIDENTIAL").upper()
        max_dist_allowed = self.standards.get(building_type, 30000)
        actual_dist = data.get("max_travel_distance", 0)
        has_dead_end = data.get("has_dead_end", False)
        exit_count = data.get("exit_access_count", 1)
        
        violations = []
        bottlenecks = []
        
        if actual_dist > max_dist_allowed:
            violations.append(f"Travel distance ({actual_dist}mm) exceeds the {max_dist_allowed}mm limit for {building_type}.")
        
        if has_dead_end:
            violations.append("Dead-end corridor detected. NBC prohibits dead-ends exceeding 6m.")
            bottlenecks.append("Dead-end corridor")
            
        if exit_count < 2 and data.get("occupancy", 0) > 20:
            violations.append("Insufficient number of exits for the current occupancy.")
            bottlenecks.append("Single exit bottleneck")
            
        is_safe = len(violations) == 0
        
        analysis = EgressAnalysis(
            max_travel_distance=max_dist_allowed,
            actual_max_distance=actual_dist,
            has_dead_end=has_dead_end,
            exit_access_count=exit_count,
            is_safe=is_safe,
            bottlenecks=bottlenecks
        )
        
        score = 1.0 - (len(violations) * 0.2)
        
        return EgressResult(
            analysis=analysis,
            compliance_score=max(0.0, score),
            violations=violations
        )
