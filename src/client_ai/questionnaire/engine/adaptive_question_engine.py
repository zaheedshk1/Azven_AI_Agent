from typing import List, Dict, Any, Optional
from src.client_ai.models.questionnaire_models import Question, QuestionnaireState
from src.client_ai.questionnaire.ontology.question_bank import QuestionBank

class ConditionalFlowEngine:
    """Handles IF/THEN logic for questionnaire branching."""

    def is_question_relevant(self, question: Question, state: QuestionnaireState) -> bool:
        """
        Checks if a question should be asked based on current state.
        """
        if not question.conditions:
            return True
        
        for condition in question.conditions:
            q_id = condition.get("question_id")
            required_value = condition.get("value")
            
            if q_id not in state.answers:
                return False
                
            actual_value = state.answers[q_id]
            
            # Simple equality check for now
            if actual_value != required_value:
                return False
                
        return True

class AdaptiveQuestionEngine:
    """Orchestrates the selection of the next best question."""

    def __init__(self):
        self.flow_engine = ConditionalFlowEngine()

    def get_next_question(self, state: QuestionnaireState) -> Optional[Question]:
        """
        Determines the next question to ask.
        """
        # Define stage order
        stages = ["PROFILE", "FAMILY", "LIFESTYLE", "BUDGET", "STYLE", "FUNCTIONAL"]
        
        for stage in stages:
            questions = QuestionBank.get_questions_by_category(stage)
            for q in questions:
                if q.id not in state.completed_questions:
                    if self.flow_engine.is_question_relevant(q, state):
                        return q
        
        return None

    def get_reasoning(self, question: Question, state: QuestionnaireState) -> List[str]:
        """
        Returns why a question was selected.
        """
        reasons = [f"Selected from category: {question.category}"]
        
        if question.conditions:
            for cond in question.conditions:
                reasons.append(f"Condition met: {cond['question_id']} == {cond['value']}")
                
        return reasons
