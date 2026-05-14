from typing import List, Dict, Any, Optional
import uuid

class OptimizationEngine:
    """
    Generates suggestions for architectural optimizations.
    """
    @staticmethod
    def suggest_optimizations(context: Dict[str, Any]) -> List[Dict[str, Any]]:
        opts = []
        
        # Dead zone reduction
        if context.get("circulation_ratio", 0) > 0.3:
            opts.append({
                "optimization_id": str(uuid.uuid4()),
                "target_area": "Circulation",
                "proposed_improvement": "Reduce corridor dead zones and redundant turns.",
                "expected_benefit": "Increased usable carpet area and improved flow."
            })
            
        # Evacuation optimization
        if context.get("travel_distance", 0) > 30:
            opts.append({
                "optimization_id": str(uuid.uuid4()),
                "target_area": "Evacuation",
                "proposed_improvement": "Relocate exits to center of building mass.",
                "expected_benefit": "Reduced emergency travel distance by approx 20%."
            })

        return opts
