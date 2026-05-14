from typing import List, Dict, Any, Optional
from src.reasoning.explainability.engine.explanation_generator import ExplanationGenerator
from src.reasoning.explainability.engine.trace_engine import TraceEngine
from src.reasoning.explainability.engine.transparency_engine import TransparencyEngine
from src.reasoning.explainability.engine.audit_engine import AuditEngine
from src.reasoning.explainability.engine.confidence_explainer import ConfidenceExplainer

class ExplainabilityEngine:
    """
    Main entry point for the Explainable AI Layer.
    Orchestrates tracing, explanation generation, audit logging, and transparency.
    """
    
    def __init__(self):
        self.generator = ExplanationGenerator()
        self.tracer = TraceEngine()
        self.transparency = TransparencyEngine()
        self.auditor = AuditEngine()
        self.confidence_explainer = ConfidenceExplainer()

    def explain_decision(self, 
                        decision_data: Dict[str, Any], 
                        context: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generates a comprehensive explainability package for a given decision.
        """
        status = decision_data.get("status", "UNKNOWN")
        reason = decision_data.get("reason", "")
        rules_involved = decision_data.get("rules", [])
        nodes_involved = decision_data.get("nodes", [])
        inputs = context.get("inputs", {})
        project_id = context.get("project_id")
        confidence = decision_data.get("confidence", 0.0)
        
        # 1. Generate Trace
        trace = self.tracer.create_trace(inputs, [r["id"] for r in rules_involved if "id" in r], nodes_involved, status)
        
        # 2. Generate Human Explanation
        explanation = self.generator.generate_full_explanation(status, reason, rules_involved, context)
        
        # 3. Generate Confidence Explanation
        conf_exp = self.confidence_explainer.explain_confidence(confidence, {
            "rule_count": len(rules_involved),
            "missing_data": context.get("missing_data", []),
            "jurisdiction_conflict": context.get("jurisdiction_conflict", False)
        })
        
        # 4. Generate Transparency Report
        transparency = self.transparency.get_decision_transparency({
            "rules": rules_involved,
            "kb_context": decision_data.get("kb_context", {}),
            "assumptions": decision_data.get("assumptions", [])
        })
        
        # 5. Log for Audit
        self.auditor.log_decision(
            action=f"VALIDATION_{status}",
            modules=["RuleEngine", "KnowledgeGraph", "ReasoningEngine"],
            path=trace.decision_chain,
            confidence=confidence,
            project_id=project_id,
            metadata={"explanation": explanation.summary}
        )
        
        return {
            "explanation": explanation.model_dump(),
            "trace": trace.model_dump(),
            "confidence": conf_exp,
            "transparency": transparency,
            "visualization": self.transparency.visualize_reasoning_flow(trace.decision_chain)
        }
