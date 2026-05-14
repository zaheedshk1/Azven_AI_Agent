import uuid
from typing import List, Dict, Any, Optional
from src.reasoning.models.reasoning_model import ReasoningModel, ReasoningStep
from src.reasoning.engine.dependency_engine import DependencyEngine
from src.reasoning.engine.trace_engine import TraceEngine
from src.reasoning.engine.explanation_engine import ExplanationEngine
from src.reasoning.engine.recommendation_engine import RecommendationEngine
from src.reasoning.engine.confidence_engine import ConfidenceEngine
from src.knowledge.repository.knowledge_repository import knowledge_repo

class ReasoningEngine:
    """
    Main orchestrator for symbolic architectural reasoning.
    """
    def __init__(self, 
                 dependency_engine: Optional[DependencyEngine] = None,
                 trace_engine: Optional[TraceEngine] = None,
                 explanation_engine: Optional[ExplanationEngine] = None,
                 recommendation_engine: Optional[RecommendationEngine] = None,
                 confidence_engine: Optional[ConfidenceEngine] = None):
        self.dependency_engine = dependency_engine or DependencyEngine()
        self.trace_engine = trace_engine or TraceEngine()
        self.explanation_engine = explanation_engine or ExplanationEngine()
        self.recommendation_engine = recommendation_engine or RecommendationEngine()
        self.confidence_engine = confidence_engine or ConfidenceEngine()

    def analyze_result(self, 
                       input_data: Dict[str, Any], 
                       status: str, 
                       reason: str, 
                       rule_id: Optional[str] = None) -> Dict[str, Any]:
        """
        Performs a full reasoning analysis of a validation result.
        """
        # 1. Gather context
        rules_involved = []
        if rule_id:
            rule = knowledge_repo.get_rule_by_id(rule_id)
            if rule:
                rules_involved.append(rule)
        
        # 2. Dependency traversal
        chain = []
        cause_effect = {"cause": "Unknown", "effects": []}
        if rule_id:
            chain = self.dependency_engine.get_rule_chain(rule_id)
            cause_effect = self.dependency_engine.get_cause_effect(rule_id)

        # 3. Generate Trace
        trace = self.trace_engine.generate_trace(
            list(input_data.keys()),
            [rule_id] if rule_id else [],
            status
        )

        # 4. Generate Explanation
        explanation = self.explanation_engine.generate_explanation(
            status, reason, rules_involved, cause_effect
        )

        # 5. Generate Recommendations
        recommendations = self.recommendation_engine.generate_recommendations(
            input_data if status == "FAIL" else {},
            rules_involved
        )

        # 6. Calculate Confidence
        confidence = self.confidence_engine.calculate_confidence(
            len(chain), len(rules_involved), len(chain) * 2
        )

        # 7. Construct Reasoning Model
        reasoning_id = str(uuid.uuid4())
        steps = self._construct_steps(input_data, rules_involved, status, reason)
        
        reasoning = ReasoningModel(
            reasoning_id=reasoning_id,
            input_data=input_data,
            steps=steps,
            confidence=confidence,
            reasoning_depth=len(chain)
        )

        return {
            "reasoning": reasoning.model_dump(),
            "trace": trace.model_dump(),
            "explanation": explanation.model_dump(),
            "recommendations": recommendations.model_dump(),
            "cause_effect": cause_effect
        }

    def _construct_steps(self, input_data, rules, status, reason) -> List[ReasoningStep]:
        steps = []
        idx = 1
        
        # Step 1: Input ingestion
        steps.append(ReasoningStep(
            step_number=idx,
            description=f"Ingested input parameters: {list(input_data.keys())}",
            evidence=input_data
        ))
        idx += 1

        # Step 2: Rule Activation
        for rule in rules:
            title = getattr(rule, 'title', None) or rule.get('title')
            steps.append(ReasoningStep(
                step_number=idx,
                description=f"Activated rule: {title}",
                rule_id=getattr(rule, 'rule_id', None) or rule.get('rule_id')
            ))
            idx += 1

        # Step 3: Final Verdict
        steps.append(ReasoningStep(
            step_number=idx,
            description=f"Decision reached: {status}. {reason}",
            evidence={"status": status, "reason": reason}
        ))
        
        return steps
