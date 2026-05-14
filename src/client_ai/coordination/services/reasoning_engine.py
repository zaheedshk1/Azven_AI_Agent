from typing import Dict, Any, List
from src.client_ai.coordination.models.coordination_models import SharedClientReasoning
from src.client_ai.services.client_semantic_service import client_semantic_service
from src.client_ai.financial.services.financial_service import FinancialService
from src.client_ai.emotional.services.emotional_service import EmotionalService

class SharedClientReasoningEngine:
    """
    Converts individual client intelligence services into a unified shared reasoning layer.
    This layer is consumed by all architectural and design agents.
    """
    def __init__(self):
        self.financial_service = FinancialService()
        self.emotional_service = EmotionalService()

    def generate_shared_reasoning(self, questionnaire_answers: Dict[str, Any], spatial_data: Dict[str, Any] = None) -> SharedClientReasoning:
        if spatial_data is None:
            spatial_data = {"rooms": []}

        # 1. Get Semantic Profile
        semantic_result = client_semantic_service.analyze_client(questionnaire_answers)
        profile = semantic_result["profile"]
        activities = semantic_result["activities"]
        
        # 2. Get Financial Analysis
        # Note: financial_service.analyze_client_finances expects questionnaire answers or mapped data
        # Mapping tier from semantic profile to help financial service
        fin_data = {**questionnaire_answers, "budget_tier": profile.get("budget_tier", "MID_RANGE")}
        fin_analysis = self.financial_service.analyze_client_finances(fin_data)
        
        # 3. Get Emotional Analysis
        emotional_analysis = self.emotional_service.analyze_emotional_intent(questionnaire_answers, spatial_data)
        
        # 4. Synthesize Shared Reasoning
        lifestyle_summary = f"{profile['category']} with {', '.join(profile['lifestyle'])} lifestyle patterns."
        emotional_summary = f"Primary mood intent: {emotional_analysis.profile.primary_intent.dominant_mood.value}. " \
                            f"Secondary: {', '.join([m.value for m in emotional_analysis.profile.primary_intent.secondary_moods])}"
        
        privacy_reqs = [f"Privacy level: {profile['privacy_preference']}"]
        if profile['family']['has_elderly']:
            privacy_reqs.append("High privacy needed for elderly members.")
        
        circulation_expectations = activities.get("spatial_requirements", [])
        
        accessibility_reqs = []
        if profile['family']['has_elderly']:
            accessibility_reqs.append("Barrier-free access for elderly.")
        if profile['family']['has_kids']:
            accessibility_reqs.append("Safety-focused zones for kids.")

        budget_constraints = {
            "tier": fin_analysis.profile.tier.value,
            "realism_score": fin_analysis.expectations.realism_score,
            "total_budget": questionnaire_answers.get("total_budget", 0)
        }
        
        luxury_expectations = fin_analysis.expectations.realism_score # Simplification for now
        
        wellness_goals = emotional_analysis.profile.wellness.priorities
        
        material_prefs = questionnaire_answers.get("preferences", {}).get("materials", [])
        
        priority_map = {
            "accessibility": 1.0 if profile['family']['has_elderly'] else 0.5,
            "privacy": 0.8 if profile['privacy_preference'] == "HIGH" else 0.5,
            "luxury": 0.9 if profile.get("is_luxury") else 0.4,
            "social": 0.9 if "SOCIAL" in profile['lifestyle'] else 0.5,
            "wellness": 0.7 if wellness_goals else 0.3
        }

        return SharedClientReasoning(
            client_id=profile["client_id"],
            lifestyle_summary=lifestyle_summary,
            emotional_intent_summary=emotional_summary,
            privacy_requirements=privacy_reqs,
            circulation_expectations=circulation_expectations,
            accessibility_requirements=accessibility_reqs,
            budget_constraints=budget_constraints,
            luxury_expectations=luxury_expectations,
            wellness_goals=wellness_goals,
            material_preferences=material_prefs,
            priority_map=priority_map
        )
