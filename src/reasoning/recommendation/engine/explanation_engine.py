from typing import List, Dict, Any, Optional

class ExplanationEngine:
    """
    Generates human-readable explanations for recommendations.
    """
    @staticmethod
    def explain(item: Dict[str, Any]) -> str:
        explanation = f"Recommended action: {item['action']}. "
        explanation += f"This was suggested because: {item['reason']}. "
        
        if item.get("rules_triggered"):
            explanation += f"It resolves issues related to: {', '.join(item['rules_triggered'])}."
            
        return explanation
