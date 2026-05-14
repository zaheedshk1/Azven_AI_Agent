from typing import List, Dict, Any, Optional
from src.reasoning.models.explanation_model import ExplanationModel

class ExplanationEngine:
    """
    Generates human-readable explanations for architectural decisions.
    """
    def __init__(self):
        pass

    def generate_explanation(self, 
                             status: str, 
                             reason: str, 
                             rules_involved: List[Any],
                             cause_effect: Dict[str, Any]) -> ExplanationModel:
        """
        Formats validation results into a structured explanation.
        """
        detailed_reasoning = []
        
        # Summary
        summary = f"Validation {status}: {reason}"
        
        # Build reasoning steps
        for rule in rules_involved:
            # Handle both dict and object
            title = getattr(rule, 'title', None) or rule.get('title', 'Unknown Rule')
            desc = getattr(rule, 'description', None) or rule.get('description', '')
            detailed_reasoning.append(f"Checked {title}: {desc}")

        if status == "FAIL":
            detailed_reasoning.append(f"Resulting Conflict: {reason}")
        
        impact_level = "HIGH" if status == "FAIL" else "LOW"

        return ExplanationModel(
            summary=summary,
            detailed_reasoning=detailed_reasoning,
            cause_effect=cause_effect,
            impact_level=impact_level
        )
