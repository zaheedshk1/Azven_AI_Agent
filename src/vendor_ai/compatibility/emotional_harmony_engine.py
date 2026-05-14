from typing import List, Dict, Any
from src.vendor_ai.compatibility.compatibility_trace_engine import CompatibilityTraceEngine

class EmotionalHarmonyEngine:
    def __init__(self):
        self.trace_engine = CompatibilityTraceEngine()

    def calculate_emotional_harmony(self, products: List[Dict[str, Any]], target_mood: str) -> Dict[str, Any]:
        """
        Reasons about the emotional resonance of a product combination.
        """
        logic = []
        harmony_score = 0.5
        mood_upper = target_mood.upper()
        
        # Analyze combinations
        materials = [p.get("material", "").upper() for p in products]
        lighting = [p for p in products if p.get("category") == "LIGHTING"]
        
        # Rule: Warm lighting + Walnut = Cozy Luxury
        if any("WALNUT" in m for m in materials) and any(l.get("temp") == "WARM" for l in lighting):
            if "COZY" in mood_upper or "LUXURY" in mood_upper:
                harmony_score += 0.4
                logic.append("Emotional Harmony: Walnut and warm lighting create a cozy luxury resonance.")
        
        # Rule: Concrete + Metal = Industrial Intensity
        if any("CONCRETE" in m for m in materials) and any("METAL" in m for m in materials):
            if "INDUSTRIAL" in mood_upper:
                harmony_score += 0.45
                logic.append("Emotional Harmony: Concrete and metal align with industrial intensity.")

        # Rule: Light Oak + White Matte = Scandinavian Calm
        if any("OAK" in m for m in materials) and any("WHITE" in p.get("color", "").upper() for p in products):
            if "CALM" in mood_upper or "SCANDINAVIAN" in mood_upper:
                harmony_score += 0.4
                logic.append("Emotional Harmony: Light oak and white tones evoke Scandinavian calm.")

        trace = self.trace_engine.generate_trace(
            "EMOTIONAL_HARMONY_ANALYSIS",
            "MULTI_PRODUCT",
            logic
        )

        return {
            "harmony_score": min(harmony_score, 1.0),
            "mood_alignment": "HIGH" if harmony_score > 0.8 else "MEDIUM",
            "logic": logic,
            "trace": trace
        }
