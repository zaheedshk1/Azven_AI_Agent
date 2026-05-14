from typing import List, Dict, Any
import uuid
from ..models.recommendation_models import InteriorRecommendation, RecommendationCategory, RecommendationPriority
from ..models.interior_models import InteriorRoomState
from ..models.boq_models import BudgetTier

class LuxuryAdvisor:
    """
    Generates recommendations to enhance visual richness and focal hierarchy.
    """
    
    def generate_recommendations(self, room_state: InteriorRoomState, budget_tier: BudgetTier) -> List[InteriorRecommendation]:
        recs = []
        
        # 1. Focal Wall check
        if not any("FOCAL" in item.metadata.get("tags", []) for item in room_state.layout.items):
            recs.append(InteriorRecommendation(
                recommendation_id=str(uuid.uuid4()),
                category=RecommendationCategory.LUXURY,
                title="Establish Focal Wall",
                description="The room lacks a clear visual hierarchy. Add a textured wall treatment or large artwork on the main wall.",
                priority=RecommendationPriority.MEDIUM,
                impact_scores={"luxury": 15, "harmony": 10},
                reasoning_trace=["Missing focal hierarchy", "Visual richness enhancement required"]
            ))
            
        # 2. Lighting Depth
        lighting = room_state.metadata.get("lighting", {})
        if not lighting.get("has_cove") and budget_tier >= BudgetTier.PREMIUM:
            recs.append(InteriorRecommendation(
                recommendation_id=str(uuid.uuid4()),
                category=RecommendationCategory.LUXURY,
                title="Add Cove Lighting",
                description="Incorporate indirect cove lighting in the false ceiling to add spatial depth and premium ambience.",
                priority=RecommendationPriority.HIGH,
                impact_scores={"luxury": 20, "ambience": 15},
                reasoning_trace=["Lighting layer deficiency", "Ambience enhancement"]
            ))
            
        # 3. Material Sophistication
        materials = room_state.metadata.get("materials", [])
        if budget_tier >= BudgetTier.LUXURY and "VENEER" not in [m.upper() for m in materials]:
            recs.append(InteriorRecommendation(
                recommendation_id=str(uuid.uuid4()),
                category=RecommendationCategory.LUXURY,
                title="Upgrade to Premium Veneers",
                description="Replace basic laminate finishes with natural wood veneers to align with the luxury budget tier.",
                priority=RecommendationPriority.MEDIUM,
                impact_scores={"luxury": 25, "harmony": 5},
                reasoning_trace=["Material tier misalignment", "Premium finish requirement"]
            ))
            
        return recs
