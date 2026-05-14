from typing import List, Dict, Any
from src.vendor_ai.compatibility.compatibility_trace_engine import CompatibilityTraceEngine

class FinishCompatibilityEngine:
    def __init__(self):
        self.trace_engine = CompatibilityTraceEngine()

    def check_finish_compatibility(self, finish_a: Dict[str, Any], finish_b: Dict[str, Any]) -> Dict[str, Any]:
        """
        Reasons about the harmony of two finishes.
        """
        type_a = finish_a.get("type", "").upper()
        type_b = finish_b.get("type", "").upper()
        
        score = 1.0
        logic = []
        is_compatible = True

        if type_a == "GLOSS" and type_b == "GLOSS":
            score *= 0.6
            logic.append("Visual Conflict: Excessive gloss can create overwhelming reflections.")
        
        if (type_a == "MATTE" and type_b == "GLOSS") or (type_a == "GLOSS" and type_b == "MATTE"):
            score *= 1.1
            logic.append("Harmony: Balanced matte and gloss finishes create visual depth.")

        if finish_a.get("is_luxury") and not finish_b.get("is_luxury"):
            score *= 0.7
            logic.append("Luxury Mismatch: Premium finish paired with non-premium finish.")

        if finish_a.get("is_coarse") and finish_b.get("is_coarse"):
            score *= 0.8
            logic.append("Texture Warning: Multiple coarse textures can be visually conflicting.")

        trace = self.trace_engine.generate_trace(
            "FINISH_COMPATIBILITY_CHECK",
            f"{finish_a.get('id', 'FIN_A')}_{finish_b.get('id', 'FIN_B')}",
            logic
        )

        return {
            "is_compatible": is_compatible,
            "harmony_score": min(score, 1.2),
            "logic": logic,
            "trace": trace
        }
