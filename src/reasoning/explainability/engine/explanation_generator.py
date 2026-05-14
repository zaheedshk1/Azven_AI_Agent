from typing import List, Dict, Any
from src.reasoning.explainability.models.explanation_model import ExplanationModel

class ExplanationGenerator:
    """
    Converts technical reasoning and rule triggers into human-readable explanations.
    """
    
    def generate_rule_explanation(self, rule_id: str, element: str, value: Any, rule_data: Dict[str, Any]) -> str:
        """
        Generates a human-readable explanation for a specific rule evaluation.
        """
        source = rule_data.get("source", "NBC")
        min_val = rule_data.get("min_value")
        max_val = rule_data.get("max_value")
        unit = rule_data.get("unit", "")
        
        if min_val is not None and value < min_val:
            return f"The {element} of {value}{unit} is below the {source} requirement of {min_val}{unit}. This may violate safety or accessibility standards."
        elif max_val is not None and value > max_val:
            return f"The {element} of {value}{unit} exceeds the {source} maximum limit of {max_val}{unit}."
        
        return f"The {element} of {value}{unit} complies with {source} standards ({min_val or 0} to {max_val or 'N/A'}{unit})."

    def format_conflict_resolution(self, resolved_by: str, overridden_rules: List[str]) -> str:
        """
        Explains why a certain rule was prioritized over others.
        """
        if not overridden_rules:
            return "No rule conflicts were detected."
            
        return f"Conflict resolved by prioritizing '{resolved_by}' over {', '.join(overridden_rules)} due to higher jurisdiction authority or specific occupancy conditions."

    def generate_full_explanation(self, 
                                 status: str, 
                                 reason: str, 
                                 rules_involved: List[Dict[str, Any]],
                                 context: Dict[str, Any]) -> ExplanationModel:
        """
        Assembles a full ExplanationModel from multiple reasoning components.
        """
        detailed_reasoning = []
        
        for rule in rules_involved:
            rid = rule.get("id", "Unknown")
            desc = rule.get("description", "No description available.")
            detailed_reasoning.append(f"Rule {rid}: {desc}")
            
        summary = f"Decision {status}: {reason}"
        
        impact = "HIGH" if status == "FAIL" else "LOW"
        if "CRITICAL" in reason.upper():
            impact = "HIGH"
        elif status == "WARN":
            impact = "MEDIUM"

        return ExplanationModel(
            summary=summary,
            detailed_reasoning=detailed_reasoning,
            cause_effect={"context": context, "reason": reason},
            impact_level=impact
        )
