from typing import List, Dict, Any, Tuple
from src.vendor_ai.compatibility.compatibility_trace_engine import CompatibilityTraceEngine

class MaterialCompatibilityEngine:
    def __init__(self):
        self.trace_engine = CompatibilityTraceEngine()

    def check_material_compatibility(self, material_a: Dict[str, Any], material_b: Dict[str, Any]) -> Dict[str, Any]:
        """
        Reasons about the compatibility of two materials.
        """
        name_a = material_a.get("name", "").upper()
        name_b = material_b.get("name", "").upper()
        
        score = 1.0
        logic = []
        is_compatible = True

        # Example rules
        if any(w in name_a for w in ["WOOD", "MDF", "PLYWOOD"]) and "MOISTURE" in material_b.get("environment", "").upper():
            score *= 0.3
            is_compatible = False
            logic.append(f"Warning: {name_a} has poor moisture resistance.")

        if any(s in name_a for s in ["STONE", "MARBLE", "GRANITE"]) and material_b.get("weight_limit", 1000) < material_a.get("weight", 0):
            score *= 0.4
            is_compatible = False
            logic.append(f"Structural Warning: {name_a} exceeds support weight limits.")

        if "METAL" in name_a and material_b.get("corrosive_env"):
            score *= 0.2
            is_compatible = False
            logic.append(f"Corrosion Warning: {name_a} is susceptible to corrosion in this environment.")

        if "VENEER" in name_a and "FINISH" in name_b:
            score *= 1.2
            logic.append(f"Synergy: {name_a} and {name_b} are a standard high-quality pairing.")

        if "GLASS" in name_a and not material_a.get("is_tempered") and material_b.get("safety_required"):
            score *= 0.5
            logic.append(f"Safety Constraint: Non-tempered glass used where safety is required.")

        trace = self.trace_engine.generate_trace(
            "MATERIAL_COMPATIBILITY_CHECK",
            f"{material_a.get('id', 'MAT_A')}_{material_b.get('id', 'MAT_B')}",
            logic
        )

        return {
            "is_compatible": is_compatible,
            "score": min(score, 1.0),
            "logic": logic,
            "trace": trace
        }
