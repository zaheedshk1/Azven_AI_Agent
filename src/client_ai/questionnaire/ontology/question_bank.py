from typing import List, Dict, Any
from src.client_ai.models.questionnaire_models import Question, QuestionType

class QuestionBank:
    """Symbolic bank of questions for client onboarding."""

    QUESTIONS = {
        "BASIC_1": Question(
            id="BASIC_1",
            category="PROFILE",
            text="How many people will live in the house?",
            type=QuestionType.NUMBER,
            impact={"family_size": 1.0}
        ),
        "BASIC_2": Question(
            id="BASIC_2",
            category="PROFILE",
            text="Do you have elderly members in your family?",
            type=QuestionType.BOOLEAN,
            impact={"accessibility_need": 1.0, "privacy_need": 0.5}
        ),
        "BASIC_3": Question(
            id="BASIC_3",
            category="PROFILE",
            text="Do you have children?",
            type=QuestionType.BOOLEAN,
            impact={"safety_need": 1.0, "play_zone_need": 1.0},
            follow_up_triggers=["KIDS_1"]
        ),
        "KIDS_1": Question(
            id="KIDS_1",
            category="FAMILY",
            text="What are the age groups of your children?",
            type=QuestionType.MULTI_CHOICE,
            options=["TODDLER", "KID", "TEENAGER"],
            conditions=[{"question_id": "BASIC_3", "value": True}]
        ),
        "LIFESTYLE_1": Question(
            id="LIFESTYLE_1",
            category="LIFESTYLE",
            text="How often do you host guests?",
            type=QuestionType.SINGLE_CHOICE,
            options=["NEVER", "OCCASIONALLY", "FREQUENTLY"],
            impact={"social_score": 0.8, "public_zone_size": 0.7}
        ),
        "WORK_1": Question(
            id="WORK_1",
            category="LIFESTYLE",
            text="Do you work from home?",
            type=QuestionType.BOOLEAN,
            impact={"workspace_intensity": 1.0, "productivity_focus": 1.0},
            follow_up_triggers=["WORK_2"]
        ),
        "WORK_2": Question(
            id="WORK_2",
            category="LIFESTYLE",
            text="Do you need a dedicated acoustically private office?",
            type=QuestionType.BOOLEAN,
            conditions=[{"question_id": "WORK_1", "value": True}],
            impact={"privacy_score": 0.9, "acoustic_priority": 1.0}
        ),
        "BUDGET_1": Question(
            id="BUDGET_1",
            category="BUDGET",
            text="Which materials do you prefer for flooring?",
            type=QuestionType.MULTI_CHOICE,
            options=["Ceramic Tile", "Vitrified Tile", "Italian Marble", "Wooden Flooring"],
            impact={"luxury_score": 0.5, "budget_category": 0.5}
        ),
        "STYLE_1": Question(
            id="STYLE_1",
            category="STYLE",
            text="What kind of look do you prefer for your interiors?",
            type=QuestionType.SINGLE_CHOICE,
            options=["Modern", "Italian Luxury", "Minimal", "Industrial", "Scandinavian"],
            impact={"style_confidence": 1.0}
        ),
        "STORAGE_1": Question(
            id="STORAGE_1",
            category="FUNCTIONAL",
            text="Do you have extensive storage requirements (e.g., hobby equipment, large wardrobes)?",
            type=QuestionType.BOOLEAN,
            impact={"storage_demand_score": 1.0}
        )
    }

    @classmethod
    def get_questions_by_category(cls, category: str) -> List[Question]:
        return [q for q in cls.QUESTIONS.values() if q.category == category]
