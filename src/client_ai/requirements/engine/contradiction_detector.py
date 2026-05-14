from typing import List, Dict, Any
from src.client_ai.requirements.models.requirement_models import ConstraintWarning, ArchitecturalRequirement

class ContradictionDetector:
    """Detects design risks and conflicting client requirements."""

    def detect_conflicts(self, requirements: List[ArchitecturalRequirement], input_data: Dict[str, Any]) -> List[ConstraintWarning]:
        """
        Identifies contradictions like 'Ultra-minimal + Maximum Storage + Low Budget'.
        """
        warnings = []
        
        # 1. Minimal vs Storage
        is_minimal = any("Minimal" in str(r.impact.get("style")) for r in requirements) or \
                     input_data.get("style_pref") == "Minimal"
        high_storage = any(r.subtype == "HIGH_STORAGE" for r in requirements) or \
                       any("storage" in r.description.lower() for r in requirements)
        
        if is_minimal and high_storage:
            warnings.append(ConstraintWarning(
                id="WARN_1",
                type="STYLE_STORAGE_CONFLICT",
                message="Ultra-minimal style conflicts with high storage requirements.",
                severity="WARNING",
                conflicting_requirements=["MINIMAL_STYLE", "HIGH_STORAGE"],
                suggested_compromise="Consider hidden/integrated cabinetry or a dedicated utility zone."
            ))

        # 2. Budget vs Luxury Intent
        budget = input_data.get("budget_category", "MEDIUM")
        is_luxury = any("LUXURY" in r.description.upper() for r in requirements)
        
        if budget == "LOW" and is_luxury:
            warnings.append(ConstraintWarning(
                id="WARN_2",
                type="BUDGET_INTENT_CONFLICT",
                message="Luxury design intent may exceed the specified low budget.",
                severity="CRITICAL",
                conflicting_requirements=["LUXURY_INTENT", "LOW_BUDGET"],
                suggested_compromise="Prioritize high-impact zones (Living) for premium finishes while using value materials elsewhere."
            ))

        return warnings
