from typing import List, Dict, Any
import uuid
from ..models.recommendation_models import InteriorRecommendation, RecommendationCategory, RecommendationPriority
from ..models.interior_models import InteriorRoomState

class SpaceEnhancementEngine:
    """
    Detects and improves spatial congestion, dead zones, and zoning efficiency.
    """
    
    def analyze_space(self, room_state: InteriorRoomState) -> List[InteriorRecommendation]:
        recs = []
        
        # 1. Congestion Analysis
        furniture_area = sum(item.metadata.get("area_sqm", 0.5) for item in room_state.layout.items)
        if furniture_area > (room_state.area_sqm * 0.45): # More than 45% covered
            recs.append(InteriorRecommendation(
                recommendation_id=str(uuid.uuid4()),
                category=RecommendationCategory.SPACE,
                title="Reduce Visual Congestion",
                description="Furniture footprint is too high for the room size. Consider smaller scale items or removing non-essential decor.",
                priority=RecommendationPriority.HIGH,
                impact_scores={"openness": 20, "circulation": 10},
                reasoning_trace=["High spatial footprint detected", "Visual clutter reduction"]
            ))
            
        # 2. Zoning Efficiency
        activities = room_state.activities
        if len(activities) > 2 and room_state.area_sqm < 20:
            recs.append(InteriorRecommendation(
                recommendation_id=str(uuid.uuid4()),
                category=RecommendationCategory.SPACE,
                title="Optimize Multipurpose Zoning",
                description="Too many activities in a small space. Use multifunctional furniture (e.g. sofa-cum-bed) to clear floor area.",
                priority=RecommendationPriority.MEDIUM,
                impact_scores={"comfort": 15, "circulation": 10},
                reasoning_trace=["Activity density high", "Multifunctional requirement"]
            ))
            
        return recs
