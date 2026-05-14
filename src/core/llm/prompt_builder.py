from typing import List, Dict, Any

class PromptBuilder:
    @staticmethod
    def build_explanation_prompt(query: str, clauses: List[str], verdict_is_allowed: bool, verdict_reason: str) -> str:
        status = "PASSED" if verdict_is_allowed else "FAILED"
        
        clauses_text = "\n".join([f"- {c}" for c in clauses[:2]])
        
        prompt = f"""
You are a regulatory compliance assistant. Your task is to EXPLAIN the following compliance verdict.
Do NOT perform your own validation. Do NOT override the verdict.

USER QUERY: {query}

VERDICT STATUS: {status}
VERDICT REASON: {verdict_reason}

RELEVANT REGULATORY CLAUSES:
{clauses_text}

INSTRUCTIONS:
1. Explain why the requirement was {status.lower()} based on the verdict reason and the provided clauses.
2. Provide a clear recommendation if it failed (e.g., how to fix it) or next steps if it passed.
3. Keep the explanation concise and professional.
4. The explanation MUST align with the VERDICT STATUS and REASON.

FORMAT YOUR RESPONSE AS:
EXPLANATION: <your explanation>
RECOMMENDATION: <your recommendation>
"""
        return prompt.strip()
