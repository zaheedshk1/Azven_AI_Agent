from typing import Dict, Any, Optional, List
from src.client_ai.models.questionnaire_models import QuestionnaireState, Answer, Question
from src.client_ai.questionnaire.engine.adaptive_question_engine import AdaptiveQuestionEngine
from src.client_ai.questionnaire.engine.scoring_engine import ScoringEngine, RequirementPriorityEngine
from src.client_ai.questionnaire.engine.onboarding_session_manager import OnboardingSessionManager, QuestionnaireTraceEngine
from src.client_ai.questionnaire.ontology.question_bank import QuestionBank
from src.client_ai.services.client_semantic_service import client_semantic_service

class QuestionnaireService:
    """Central service for intelligent client onboarding."""

    def __init__(self):
        self.session_manager = OnboardingSessionManager()
        self.adaptive_engine = AdaptiveQuestionEngine()
        self.scoring_engine = ScoringEngine()
        self.priority_engine = RequirementPriorityEngine()
        self.trace_engine = QuestionnaireTraceEngine()

    def start_onboarding(self, client_id: str) -> Dict[str, Any]:
        session_id = self.session_manager.start_session(client_id)
        state = self.session_manager.get_state(session_id)
        
        next_q = self.adaptive_engine.get_next_question(state)
        
        return {
            "session_id": session_id,
            "next_question": next_q.model_dump() if next_q else None,
            "progress": 0.0
        }

    def submit_answer(self, session_id: str, answer: Answer) -> Dict[str, Any]:
        state = self.session_manager.get_state(session_id)
        if not state:
            raise ValueError(f"Session {session_id} not found")
        
        question = QuestionBank.QUESTIONS.get(answer.question_id)
        if not question:
            raise ValueError(f"Question {answer.question_id} not found")

        # 1. Update State
        state.answers[answer.question_id] = answer.value
        if answer.question_id not in state.completed_questions:
            state.completed_questions.append(answer.question_id)
        
        # 2. Update Scores
        self.scoring_engine.update_scores(state, question, answer.value)
        
        # 3. Get Next Question
        next_q = self.adaptive_engine.get_next_question(state)
        if not next_q:
            state.is_complete = True
            
        # 4. Generate Trace
        reasoning = self.adaptive_engine.get_reasoning(next_q, state) if next_q else ["Onboarding complete"]
        trace = self.trace_engine.create_trace(session_id, "ANSWER_RECEIVED", answer.question_id, reasoning)
        
        # 5. Build current profile preview
        profile_data = client_semantic_service.analyze_client(state.answers)
        
        # 6. Calculate progress
        total_q = len(QuestionBank.QUESTIONS)
        progress = len(state.completed_questions) / total_q if total_q > 0 else 0
        
        return {
            "session_id": session_id,
            "next_question": next_q.model_dump() if next_q else None,
            "scores": state.scores,
            "is_complete": state.is_complete,
            "trace": trace.model_dump(),
            "progress": progress,
            "current_profile": profile_data["profile"],
            "activities": profile_data["activities"]
        }

    def get_summary(self, session_id: str) -> Dict[str, Any]:
        state = self.session_manager.get_state(session_id)
        if not state:
            raise ValueError(f"Session {session_id} not found")
            
        priorities = self.priority_engine.calculate_priorities(state)
        
        return {
            "session_id": session_id,
            "client_id": state.client_id,
            "answers": state.answers,
            "scores": state.scores,
            "priorities": priorities,
            "is_complete": state.is_complete
        }

# Global singleton
questionnaire_service = QuestionnaireService()
