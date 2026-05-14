from typing import List, Dict, Any
import uuid
from ..models.recommendation_models import InteriorRecommendation, RecommendationCategory, RecommendationPriority
from ..models.interior_models import InteriorRoomState
from ..ontology.style_types import InteriorStyle

class StyleAdvisor:
    """
    Detects and suggests fixes for style inconsistencies in interior design.
    """
    
    def generate_recommendations(self, room_state: InteriorRoomState) -> List[InteriorRecommendation]:
        recs = []
        base_style = room_state.layout.style
        
        # 1. Furniture style mismatch
        mismatched_items = [
            item for item in room_state.layout.items 
            if item.metadata.get("style") and item.metadata.get("style") != base_style
        ]
        
        if len(mismatched_items) > 0:
            recs.append(InteriorRecommendation(
                recommendation_id=str(uuid.uuid4()),
                category=RecommendationCategory.STYLE,
                title="Resolve Style Inconsistency",
                description=f"Detected items ({len(mismatched_items)}) that do not align with the {base_style.value} theme. Consider replacing them with stylistically coherent alternatives.",
                priority=RecommendationPriority.MEDIUM,
                impact_scores={"harmony": 20, "luxury": 10},
                reasoning_trace=["Style conflict detected", "Aesthetic harmony preservation"]
            ))
            
        # 2. Material-Style alignment
        materials = [m.upper() for m in room_state.metadata.get("materials", [])]
        if base_style == InteriorStyle.MINIMALIST and any(m in materials for m in ["GOLD", "ORNATE", "CLASSIC"]):
            recs.append(InteriorRecommendation(
                recommendation_id=str(uuid.uuid4()),
                category=RecommendationCategory.STYLE,
                title="Align Materials with Minimalism",
                description="Ornate or gold-heavy materials detected in a Minimalist design. Switch to matte finishes or monochrome palettes.",
                priority=RecommendationPriority.HIGH,
                impact_scores={"harmony": 15, "luxury": 5},
                reasoning_trace=["Material-Style misalignment", "Minimalist principle violation"]
            ))
            
        return recs
