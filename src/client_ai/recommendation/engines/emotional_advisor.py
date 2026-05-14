from typing import List, Dict, Any
from ...emotional.models.emotional_models import MoodType
from ..models.recommendation_models import ClientRecommendation, RecommendationCategory, RecommendationPriority

class EmotionalImprovementAdvisor:
    def __init__(self):
        pass

    def enhance_mood(self, mood_intent: MoodType) -> List[ClientRecommendation]:
        recommendations = []
        
        if mood_intent == MoodType.CALM:
            recommendations.append(ClientRecommendation(
                id="EM_001",
                title="Layered Indirect Lighting",
                description="Use warm cove lighting (2700K) to create a shadow-free, calming environment.",
                category=RecommendationCategory.EMOTIONAL_IMPROVEMENT,
                priority=RecommendationPriority.HIGH,
                impact_score=0.9,
                feasibility_score=0.9,
                reasoning="Indirect lighting reduces visual stress and promotes relaxation."
            ))
            recommendations.append(ClientRecommendation(
                id="EM_002",
                title="Clutter-Free Minimalism",
                description="Prioritize handle-less cabinetry and hidden storage to reduce cognitive load.",
                category=RecommendationCategory.EMOTIONAL_IMPROVEMENT,
                priority=RecommendationPriority.MEDIUM,
                impact_score=0.8,
                feasibility_score=0.85,
                reasoning="Reducing visual clutter is the primary psychological driver for a calm atmosphere."
            ))

        elif mood_intent == MoodType.LUXURIOUS:
            recommendations.append(ClientRecommendation(
                id="EM_003",
                title="Focal Symmetrical Layout",
                description="Align furniture along a central axis to create a sense of grandeur and stability.",
                category=RecommendationCategory.EMOTIONAL_IMPROVEMENT,
                priority=RecommendationPriority.MEDIUM,
                impact_score=0.7,
                feasibility_score=0.8,
                reasoning="Symmetry is perceived as a luxury signal due to its association with classical order."
            ))

        # Wellness defaults
        recommendations.append(ClientRecommendation(
            id="EM_004",
            title="Biophilic Air Purification",
            description="Integrate indoor plants like Snake Plant or Peace Lily for natural air quality and mood boost.",
            category=RecommendationCategory.EMOTIONAL_IMPROVEMENT,
            priority=RecommendationPriority.LOW,
            impact_score=0.5,
            feasibility_score=0.95,
            reasoning="Connection to nature is scientifically proven to reduce cortisol levels."
        ))

        return recommendations
