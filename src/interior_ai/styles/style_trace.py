from typing import List, Dict, Any, Optional
from datetime import datetime
from ..models.style_models import StyleTrace
from ..ontology.style_types import InteriorStyle

class StyleTraceEngine:
    """
    Generates explainable symbolic traces for style-related decisions.
    """
    
    def generate_trace(self, operation: str, style_context: Optional[InteriorStyle], logic_steps: List[str], impact_score: float = 0.0) -> StyleTrace:
        return StyleTrace(
            operation=operation,
            style_context=style_context,
            logic_steps=logic_steps,
            impact_score=impact_score,
            timestamp=datetime.now()
        )

    def explain_recommendation(self, recommendation: str, style_target: str, reasoning: List[str]) -> Dict[str, Any]:
        return {
            "recommendation": recommendation,
            "style_target": style_target,
            "reasoning_trace": reasoning,
            "impact_score": 0.9 # Symbolic high impact
        }
