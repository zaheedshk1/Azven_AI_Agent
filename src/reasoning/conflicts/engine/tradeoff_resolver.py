from typing import List, Dict, Any
from src.reasoning.context.engine.tradeoff_engine import TradeoffEngine

class TradeoffResolver:
    """
    Resolves competing spatial and performance priorities.
    """
    @staticmethod
    def resolve_spatial_conflict(parameter: str, options: List[float], priorities: List[str]) -> Dict[str, Any]:
        # Simple logic: safety-first resolution
        is_safety_critical = any(p.upper() in ["LIFE_SAFETY", "EVACUATION", "FIRE_SAFETY"] for p in priorities)
        
        if is_safety_critical:
            resolved_val = max(options)
            logic = f"Prioritizing maximum {parameter} for life safety compliance."
        else:
            resolved_val = sum(options) / len(options)
            logic = f"Applying balanced average for {parameter} to optimize space vs function."

        return {
            "parameter": parameter,
            "resolved_value": resolved_val,
            "logic": logic,
            "is_safety_driven": is_safety_critical
        }
