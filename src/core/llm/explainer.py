from src.core.llm.client import GeminiClient
from src.core.llm.prompt_builder import PromptBuilder
from src.core.contracts.types import VerdictResult
from typing import List, Dict, Any, Optional

class LLMExplainer:
    def __init__(self, api_key: Optional[str] = None):
        self.client = GeminiClient(api_key)
        self.prompt_builder = PromptBuilder()

    def explain(self, query: str, clauses: List[str], verdict: VerdictResult) -> Dict[str, str]:
        prompt = self.prompt_builder.build_explanation_prompt(
            query=query,
            clauses=clauses,
            verdict_is_allowed=verdict.is_allowed,
            verdict_reason=verdict.reason
        )
        
        raw_response = self.client.generate_text(prompt)
        
        parsed = self._parse_response(raw_response)
        
        # Safety Layer: If explanation contradicts verdict, fallback or reject.
        if self._is_contradictory(parsed["explanation"], verdict.is_allowed):
            parsed["explanation"] = f"Manual Override (Safety): {verdict.reason}"
            parsed["recommendation"] = "Please consult the regulatory manual for detailed next steps."
            
        return parsed

    def _parse_response(self, text: str) -> Dict[str, str]:
        explanation = ""
        recommendation = ""
        
        lines = text.split("\n")
        for line in lines:
            if line.upper().startswith("EXPLANATION:"):
                explanation = line[len("EXPLANATION:"):].strip()
            elif line.upper().startswith("RECOMMENDATION:"):
                recommendation = line[len("RECOMMENDATION:"):].strip()
        
        if not explanation:
            explanation = text # Fallback to full text if parsing fails
            
        return {
            "explanation": explanation,
            "recommendation": recommendation
        }

    def _is_contradictory(self, explanation: str, is_allowed: bool) -> bool:
        """
        Simple heuristic safety check. 
        If verdict is FAILED but explanation contains too many 'allowed' keywords, 
        or vice versa, it might be contradictory.
        """
        explanation_lower = explanation.lower()
        if not is_allowed:
            # Verdict is FAILED. If explanation sounds too positive, it might be wrong.
            positive_keywords = ["fully complies", "is allowed", "meets all requirements", "is valid"]
            for word in positive_keywords:
                if word in explanation_lower:
                    return True
        else:
            # Verdict is PASSED. If explanation sounds too negative, it might be wrong.
            negative_keywords = ["does not comply", "is insufficient", "fails to meet", "is too narrow"]
            for word in negative_keywords:
                if word in explanation_lower:
                    return True
        
        return False
