from typing import List, Dict, Any
from ..models.circulation_models import EvacuationResult

class EvacuationEngine:
    """
    Analyzes exit reachability and evacuation continuity.
    """
    def analyze_evacuation(self, graph: Dict[str, Any], exit_nodes: List[str], travel_distances: Dict[str, float]) -> EvacuationResult:
        reachability = all(node in travel_distances for node in graph if node not in exit_nodes)
        max_dist = max(travel_distances.values()) if travel_distances else 0.0
        
        warnings = []
        if not reachability:
            warnings.append("Some rooms cannot reach any emergency exit.")
        if max_dist > 30000: # 30m limit for residential/typical
            warnings.append(f"Maximum travel distance ({max_dist/1000:.1f}m) exceeds standard 30m limit.")
            
        score = 1.0
        if not reachability: score -= 0.5
        if max_dist > 30000: score -= 0.3
        
        return EvacuationResult(
            exit_reachability=reachability,
            max_travel_distance_mm=max_dist,
            dead_end_lengths={}, # Calculated by orchestrator if needed
            evacuation_score=max(0.0, score),
            warnings=warnings
        )
