from typing import List, Dict, Any
from src.planning.layout.models.layout_model import LayoutModel

class OptimizationEngine:
    """
    Generates deterministic architectural optimizations for layout improvements.
    """
    
    def generate_optimizations(self, layout: LayoutModel, results: Dict[str, Any]) -> List[str]:
        optimizations = []
        
        eff = results.get("efficiency", {})
        if eff.get("score", 0) < 0.7:
            optimizations.append("Layout is highly inefficient. Consider centralizing circulation or combining small dead spaces.")
            
        daylight = results.get("daylight", {})
        if daylight.get("lit_rooms_ratio", 0) < 0.6:
            optimizations.append("Low daylight access. Increase exterior wall exposure for living and sleeping areas.")
            
        vent = results.get("ventilation", {})
        if vent.get("ventilated_toilets_ratio", 0) < 0.5:
            optimizations.append("Poor toilet ventilation. Relocate toilets to perimeter or introduce vertical ventilation ducts.")

        # Specific adjacency optimizations
        flow = results.get("flow", {})
        for a in flow.get("analyses", []):
            if a.get("efficiency_score", 0) < 0.5:
                optimizations.append(f"Optimize {a.get('path_name')}: {a.get('reasoning')}")

        return list(set(optimizations))
