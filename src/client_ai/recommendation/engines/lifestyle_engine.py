from typing import List, Dict, Any
from ..models.recommendation_models import ClientRecommendation, RecommendationCategory, RecommendationPriority

class LifestyleRecommendationEngine:
    def __init__(self):
        pass

    def generate_recommendations(self, client_profile: Dict[str, Any]) -> List[ClientRecommendation]:
        recommendations = []
        lifestyle = client_profile.get("lifestyle", [])
        family = client_profile.get("family_structure", {})
        
        # WFH Logic
        if any("work_from_home" in str(l).lower() for l in lifestyle):
            recommendations.append(ClientRecommendation(
                id="LS_001",
                title="Acoustic Office Zoning",
                description="Position the home office in a low-traffic zone with acoustic treatment for deep focus.",
                category=RecommendationCategory.LIFESTYLE,
                priority=RecommendationPriority.HIGH,
                impact_score=0.9,
                feasibility_score=0.8,
                reasoning="WFH clients require high acoustic privacy to maintain productivity."
            ))
            recommendations.append(ClientRecommendation(
                id="LS_002",
                title="Ergonomic Dual-Monitor Desk",
                description="Plan for a 1500mm+ desk to support dual monitors and ergonomic equipment.",
                category=RecommendationCategory.LIFESTYLE,
                priority=RecommendationPriority.MEDIUM,
                impact_score=0.7,
                feasibility_score=0.9,
                reasoning="Improving workspace ergonomics directly impacts long-term health and comfort."
            ))

        # Kids Logic
        if family.get("has_kids", False) or family.get("kid_count", 0) > 0:
            recommendations.append(ClientRecommendation(
                id="LS_003",
                title="Supervised Play Zone",
                description="Integrate a play area visible from the kitchen or living room for safe supervision.",
                category=RecommendationCategory.LIFESTYLE,
                priority=RecommendationPriority.HIGH,
                impact_score=0.85,
                feasibility_score=0.75,
                reasoning="Visibility of play zones ensures safety while parents perform other tasks."
            ))

        # Social/Guests Logic
        if any("social" in str(l).lower() or "guests" in str(l).lower() for l in lifestyle):
             recommendations.append(ClientRecommendation(
                id="LS_004",
                title="Expandable Dining Area",
                description="Utilize a flexible dining layout that can expand for 8+ guests during social events.",
                category=RecommendationCategory.LIFESTYLE,
                priority=RecommendationPriority.MEDIUM,
                impact_score=0.8,
                feasibility_score=0.85,
                reasoning="Adapting to guest loads prevents overcrowding during social gatherings."
            ))

        return recommendations
