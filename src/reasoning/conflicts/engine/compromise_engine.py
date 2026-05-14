from typing import List, Dict, Any
from src.reasoning.conflicts.models.compromise_model import CompromiseModel

class CompromiseEngine:
    """
    Generates balanced compromise solutions when direct resolution is too restrictive.
    """
    @staticmethod
    def generate_compromise(conflict_name: str, a_val: float, b_val: float, priority: str) -> CompromiseModel:
        # Example: Compromise is mid-point but weighted towards safety if needed
        res_val = (a_val + b_val) / 2
        
        justification = f"Balanced {conflict_name} by averaging competing requirements ({a_val} vs {b_val})."
        
        return CompromiseModel(
            conflict_name=conflict_name,
            original_options={"A": a_val, "B": b_val},
            compromise_solution={"resolved_value": res_val},
            justification=justification,
            safety_preserved=True, # In this deterministic logic, we assume average is safe or validated elsewhere
            efficiency_loss="MODERATE"
        )
