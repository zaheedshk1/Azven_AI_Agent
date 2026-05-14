from typing import Dict, Any, List
from src.client_ai.models.questionnaire_models import Question, QuestionnaireState

class ScoringEngine:
    """Calculates symbolic scores based on questionnaire answers."""

    def update_scores(self, state: QuestionnaireState, question: Question, answer_value: Any):
        """
        Updates state scores based on a new answer.
        """
        impact = question.impact
        for score_key, multiplier in impact.items():
            current_score = state.scores.get(score_key, 0.0)
            
            # Simple linear scoring for now
            if isinstance(answer_value, bool):
                val = 1.0 if answer_value else 0.0
            elif isinstance(answer_value, (int, float)):
                val = float(answer_value) / 10.0 # Normalize roughly
            elif isinstance(answer_value, str):
                val = 1.0 # Presence of choice
            else:
                val = 0.5
                
            state.scores[score_key] = current_score + (val * multiplier)

class RequirementPriorityEngine:
    """Ranks client requirements into priority tiers."""

    def calculate_priorities(self, state: QuestionnaireState) -> Dict[str, List[str]]:
        """
        Categorizes requirements into HIGH, MEDIUM, LOW tiers.
        """
        priorities = {"HIGH": [], "MEDIUM": [], "LOW": []}
        
        # Example logic: Elderly or Kids presence makes accessibility/safety HIGH priority
        if state.answers.get("BASIC_2") is True:
            priorities["HIGH"].append("ELDERLY_ACCESSIBILITY")
        if state.answers.get("BASIC_3") is True:
            priorities["HIGH"].append("KIDS_SAFETY")
            
        if state.answers.get("WORK_1") is True:
            priorities["HIGH" if state.answers.get("WORK_2") else "MEDIUM"].append("REMOTE_WORKSPACE")
            
        if state.scores.get("luxury_score", 0) > 2.0:
            priorities["MEDIUM"].append("PREMIUM_FINISHES")
        else:
            priorities["LOW"].append("PREMIUM_FINISHES")
            
        return priorities
