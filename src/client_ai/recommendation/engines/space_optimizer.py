from typing import List, Dict, Any
from ..models.recommendation_models import ClientRecommendation, RecommendationCategory, RecommendationPriority

class SpaceOptimizationAdvisor:
    def __init__(self):
        pass

    def optimize_space(self, spatial_data: Dict[str, Any]) -> List[ClientRecommendation]:
        recommendations = []
        rooms = spatial_data.get("rooms", [])
        corridors = spatial_data.get("corridors", [])
        
        # Dead Corridor Detection
        if any(c.get("length", 0) > 3000 and c.get("width", 0) < 1200 for c in corridors):
            recommendations.append(ClientRecommendation(
                id="SP_001",
                title="Reduce Dead Corridors",
                description="Merge long narrow corridors with adjacent rooms to increase usable floor area.",
                category=RecommendationCategory.SPACE_OPTIMIZATION,
                priority=RecommendationPriority.MEDIUM,
                impact_score=0.8,
                feasibility_score=0.6,
                reasoning="Wasted circulation area reduces the ROI of the built space."
            ))

        # Openness Logic
        if spatial_data.get("open_layout", False):
            recommendations.append(ClientRecommendation(
                id="SP_002",
                title="Visual Partitioning",
                description="Use glass dividers or decorative screens to maintain openness while defining zones.",
                category=RecommendationCategory.SPACE_OPTIMIZATION,
                priority=RecommendationPriority.LOW,
                impact_score=0.6,
                feasibility_score=0.9,
                reasoning="Defining zones in an open layout improves spatial purpose without losing light."
            ))

        # Storage Efficiency
        recommendations.append(ClientRecommendation(
            id="SP_003",
            title="Wardrobe Wall Integration",
            description="Recess wardrobes into walls to create flush surfaces and increase room movement space.",
            category=RecommendationCategory.SPACE_OPTIMIZATION,
            priority=RecommendationPriority.MEDIUM,
            impact_score=0.75,
            feasibility_score=0.8,
            reasoning="Recessed storage reduces visual bulk and improves circulation ergonomics."
        ))

        return recommendations
