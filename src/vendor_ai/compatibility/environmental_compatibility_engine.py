from typing import List, Dict, Any
from src.vendor_ai.compatibility.compatibility_trace_engine import CompatibilityTraceEngine

class EnvironmentalCompatibilityEngine:
    def __init__(self):
        self.trace_engine = CompatibilityTraceEngine()

    def check_environmental_compatibility(self, product: Dict[str, Any], environment: Dict[str, Any]) -> Dict[str, Any]:
        """
        Reasons about the suitability of a product for an environment.
        """
        env_type = environment.get("type", "").upper()
        moisture_level = environment.get("moisture_level", 0.5)
        logic = []
        is_suitable = True
        score = 1.0

        if env_type == "WET_AREA" and not product.get("is_waterproof"):
            is_suitable = False
            score *= 0.1
            logic.append(f"Environmental Mismatch: Non-waterproof product in {env_type}.")

        if moisture_level > 0.7 and product.get("moisture_sensitivity") == "HIGH":
            score *= 0.4
            logic.append(f"Moisture Warning: High sensitivity product in humid environment.")

        if environment.get("high_sunlight") and not product.get("uv_resistant"):
            score *= 0.6
            logic.append("UV Risk: Non-UV resistant product in high sunlight area.")

        if environment.get("heat_exposure") and product.get("heat_sensitivity") == "HIGH":
            score *= 0.5
            logic.append("Heat Warning: High heat sensitivity product in heat exposure area.")

        trace = self.trace_engine.generate_trace(
            "ENVIRONMENTAL_COMPATIBILITY_CHECK",
            product.get("id", "PROD_UNKNOWN"),
            logic
        )

        return {
            "is_suitable": is_suitable,
            "suitability_score": score,
            "logic": logic,
            "trace": trace
        }
