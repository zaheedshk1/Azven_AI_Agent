from typing import List, Dict, Any
from src.vendor_ai.services.compatibility_service import CompatibilityService
from src.vendor_ai.compatibility.compatibility_trace_engine import CompatibilityTraceEngine

class CompatibilityOrchestrator:
    def __init__(self):
        self.service = CompatibilityService()
        self.trace_engine = CompatibilityTraceEngine()

    def orchestrate_compatibility(self, products: List[Dict[str, Any]], context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Aggregates compatibility signals across all dimensions.
        """
        logic = ["Initiating multi-dimensional compatibility orchestration."]
        
        # 1. Structural Checks
        structural_results = [self.service.check_structural(p, context) for p in products]
        logic.append(f"Performed {len(structural_results)} structural safety checks.")

        # 2. Environmental Checks
        env_results = [self.service.check_environmental(p, context.get("environment", {})) for p in products]
        logic.append(f"Performed {len(env_results)} environmental suitability checks.")

        # 3. Emotional Harmony
        emotional_result = self.service.check_emotional_harmony(products, context.get("target_mood", "Cozy"))
        logic.append("Analyzed emotional harmony and mood alignment.")

        # 4. Installation Dependencies
        install_result = self.service.check_installations(products)
        logic.append("Analyzed installation sequencing and dependencies.")

        # 5. Global Conflicts
        conflict_result = self.service.check_conflicts(products, context)
        logic.append("Performed global conflict detection (Budget, Style, Durability).")

        # Aggregate Score
        avg_suitability = sum(r.get("suitability_score", 1.0) for r in env_results) / len(env_results) if env_results else 1.0
        final_score = (avg_suitability * 0.4 + emotional_result.get("harmony_score", 0.5) * 0.4 + (0.0 if conflict_result.get("has_critical_conflicts") else 1.0) * 0.2)

        trace = self.trace_engine.generate_trace(
            "COMPATIBILITY_ORCHESTRATION",
            "MULTI_PRODUCT",
            logic
        )

        return {
            "final_compatibility_score": round(final_score, 2),
            "harmony_score": emotional_result.get("harmony_score"),
            "risk_level": "CRITICAL" if conflict_result.get("has_critical_conflicts") else "LOW",
            "structural_analysis": structural_results,
            "environmental_analysis": env_results,
            "emotional_analysis": emotional_result,
            "installation_analysis": install_result,
            "conflicts": conflict_result.get("conflicts"),
            "trace": trace
        }
