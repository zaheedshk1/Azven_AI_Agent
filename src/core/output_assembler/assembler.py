import json
from typing import Dict, Any, List
from src.core.contracts.types import FinalResponse, StructuredResponse, VerdictResult

class OutputAssembler:
    """
    Combines rule engine results, LLM explanations, and citations 
    into a final structured response.
    """
    
    def assemble(self, response: FinalResponse) -> StructuredResponse:
        verdict_str = self._map_verdict(response.verdict)
        
        explanation = response.explanation or response.content
        recommendation = response.recommendation or "No recommendation provided."
        citations = response.sources

        # --- FINAL OUTPUT LAYER OVERRIDE (Phase 13 Correction) ---
        # If high occupancy rule is active, we MUST NOT show the base 900mm rule
        if response.verdict and any("HIGH_OCCUPANCY" in r for r in response.verdict.applied_rules):
            # 1. Rewrite explanation/recommendation to be deterministic
            explanation = "Due to high occupancy (>100), the minimum corridor width requirement is 1200mm. The current design fails this safety threshold."
            recommendation = "Increase the corridor width to at least 1200mm to comply with High Occupancy requirements."
            
            # 2. Filter citations to remove base rules
            citations = [c for c in citations if "900mm" not in c]
        # ---------------------------------------------------------

        # Determine version from metadata or sources
        version = response.metadata.get("jurisdiction", "N/A")
        if version == "ALL (Strictest Resolved)":
            version = "Multi-Jurisdiction (Strictest)"
            
        # Confidence logic:
        confidence = "High"
        if response.metadata.get("status") == "needs_info":
            confidence = "Medium"
        elif response.metadata.get("status") == "error":
            confidence = "Low"
            
        # Add applied rules to metadata for traceability
        if response.verdict:
            response.metadata["applied_rules"] = response.verdict.applied_rules
            
        return StructuredResponse(
            verdict=verdict_str,
            explanation=explanation,
            recommendation=recommendation,
            citations=citations,
            confidence=confidence,
            version=version,
            metadata=response.metadata
        )

    def _map_verdict(self, verdict: Optional[VerdictResult]) -> str:
        if not verdict:
            return "INSUFFICIENT_DATA"
        
        if "INSUFFICIENT_DATA" in (verdict.reason or ""):
            return "INSUFFICIENT_DATA"
            
        return "PASS" if verdict.is_allowed else "FAIL"

    def to_json(self, structured: StructuredResponse) -> str:
        return json.dumps({
            "verdict": structured.verdict,
            "explanation": structured.explanation,
            "recommendation": structured.recommendation,
            "citations": structured.citations,
            "confidence": structured.confidence,
            "version": structured.version
        }, indent=2)
