from typing import List, Dict, Any
import uuid
from ..models.recommendation_models import InteriorRecommendation, RecommendationCategory, RecommendationPriority
from ..models.interior_models import InteriorRoomState
from ..models.boq_models import BudgetTier

class BudgetAdvisor:
    """
    Provides smart alternatives to preserve aesthetics while optimizing costs.
    """
    
    def generate_recommendations(self, room_state: InteriorRoomState, budget_tier: BudgetTier) -> List[InteriorRecommendation]:
        recs = []
        
        # 1. Premium vs Luxury Material substitution
        if budget_tier == BudgetTier.PREMIUM:
            materials = [m.upper() for m in room_state.metadata.get("materials", [])]
            if "SOLID_WOOD" in materials:
                recs.append(InteriorRecommendation(
                    recommendation_id=str(uuid.uuid4()),
                    category=RecommendationCategory.BUDGET,
                    title="Optimize Wood Usage",
                    description="Replace solid wood components with high-grade veneer on plywood to achieve the same visual look at 40% lower cost.",
                    priority=RecommendationPriority.LOW,
                    impact_scores={"harmony": 0, "luxury": -5},
                    reasoning_trace=["Budget tier optimization", "Material value engineering"],
                    suggested_alternatives=["Veneer on HDMR", "High-pressure laminate"]
                ))
                
        # 2. Lighting optimization
        lighting = room_state.metadata.get("lighting", {})
        if lighting.get("spotlight_count", 0) > 12 and room_state.area_sqm < 20:
            recs.append(InteriorRecommendation(
                recommendation_id=str(uuid.uuid4()),
                category=RecommendationCategory.BUDGET,
                title="Consolidate Lighting Fixtures",
                description="Excessive spotlights detected. Reduce count and use COB lights for better beam focus and lower electrical/BOQ cost.",
                priority=RecommendationPriority.MEDIUM,
                impact_scores={"ambience": 5, "harmony": 5},
                reasoning_trace=["Over-provisioning detected", "Electrical BOQ optimization"]
            ))
            
        # 3. Wardrobe optimization
        wardrobes = [item for item in room_state.layout.items if "WARDROBE" in item.element_type.upper()]
        if wardrobes and budget_tier <= BudgetTier.MID_RANGE:
            recs.append(InteriorRecommendation(
                recommendation_id=str(uuid.uuid4()),
                category=RecommendationCategory.BUDGET,
                title="Switch to Modular Wardrobes",
                description="Custom carpentry is driving up costs. Use modular carcass systems to save on labor and time.",
                priority=RecommendationPriority.HIGH,
                impact_scores={"comfort": 0, "harmony": -5},
                reasoning_trace=["Labor cost optimization", "Timeline efficiency"]
            ))
            
        return recs
