from typing import List, Dict, Any
import uuid
from ..models.recommendation_models import InteriorRecommendation, RecommendationCategory, RecommendationPriority
from ..models.interior_models import InteriorRoomState

class CirculationAdvisor:
    """
    Analyzes and improves physical flow and accessibility within the interior space.
    """
    
    def generate_recommendations(self, room_state: InteriorRoomState) -> List[InteriorRecommendation]:
        recs = []
        
        # 1. Main Path Width
        min_width = room_state.metadata.get("min_path_width_mm", 900)
        if min_width < 900:
            recs.append(InteriorRecommendation(
                recommendation_id=str(uuid.uuid4()),
                category=RecommendationCategory.CIRCULATION,
                title="Increase Circulation Width",
                description=f"Current minimum path is {min_width}mm. Shift furniture to achieve at least 900mm for comfortable movement.",
                priority=RecommendationPriority.CRITICAL,
                impact_scores={"circulation": 25, "comfort": 15},
                reasoning_trace=["Narrow path detected", "Ergonomic violation"]
            ))
            
        # 2. Blocked Openings
        if room_state.metadata.get("blocked_openings"):
            recs.append(InteriorRecommendation(
                recommendation_id=str(uuid.uuid4()),
                category=RecommendationCategory.CIRCULATION,
                title="Clear Window Obstructions",
                description="One or more openings are partially blocked by furniture. Relocate items to restore visual and physical access.",
                priority=RecommendationPriority.HIGH,
                impact_scores={"circulation": 15, "openness": 20},
                reasoning_trace=["Opening obstruction detected", "Natural light/access restoration"]
            ))
            
        # 3. Dead Zones
        area = room_state.area_sqm
        item_count = len(room_state.layout.items)
        if area > 25 and item_count < 3:
            recs.append(InteriorRecommendation(
                recommendation_id=str(uuid.uuid4()),
                category=RecommendationCategory.CIRCULATION,
                title="Utilize Dead Zones",
                description="Large unutilized areas detected. Consider adding a seating corner or accent console to balance the space.",
                priority=RecommendationPriority.LOW,
                impact_scores={"comfort": 10, "harmony": 10},
                reasoning_trace=["Inefficient spatial zoning", "Dead zone detection"]
            ))
            
        return recs
