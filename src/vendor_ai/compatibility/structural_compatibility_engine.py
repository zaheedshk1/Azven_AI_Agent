from typing import List, Dict, Any
from src.vendor_ai.compatibility.compatibility_trace_engine import CompatibilityTraceEngine

class StructuralCompatibilityEngine:
    def __init__(self):
        self.trace_engine = CompatibilityTraceEngine()

    def check_structural_compatibility(self, product: Dict[str, Any], context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Reasons about structural safety and feasibility.
        """
        weight = product.get("weight_kg", 0)
        support_capacity = context.get("support_capacity_kg", 500)
        logic = []
        is_safe = True
        risk_level = "LOW"

        if weight > support_capacity:
            is_safe = False
            risk_level = "CRITICAL"
            logic.append(f"Structural Violation: Product weight ({weight}kg) exceeds support capacity ({support_capacity}kg).")
        elif weight > support_capacity * 0.8:
            risk_level = "HIGH"
            logic.append(f"Structural Warning: Product weight ({weight}kg) is near support capacity limit.")

        if product.get("mount_type") == "CEILING" and context.get("ceiling_type") == "FALSE_CEILING":
            if not product.get("has_specialized_mount"):
                risk_level = "HIGH"
                logic.append("Installation Risk: Ceiling-mounted product on false ceiling requires specialized support.")

        if product.get("vibration_level", 0) > 5 and context.get("is_lightweight_partition"):
            risk_level = "MEDIUM"
            logic.append("Vibration Risk: Product with significant vibration mounted on lightweight partition.")

        trace = self.trace_engine.generate_trace(
            "STRUCTURAL_COMPATIBILITY_CHECK",
            product.get("id", "PROD_UNKNOWN"),
            logic
        )

        return {
            "is_safe": is_safe,
            "risk_level": risk_level,
            "logic": logic,
            "trace": trace
        }
