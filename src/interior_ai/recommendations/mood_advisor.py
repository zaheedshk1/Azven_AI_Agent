from typing import List, Dict, Any
import uuid
from ..models.recommendation_models import InteriorRecommendation, RecommendationCategory, RecommendationPriority
from ..models.interior_models import InteriorRoomState

class MoodAdvisor:
    """
    Analyzes emotional-space reasoning and suggests mood enhancements.
    """
    
    def generate_recommendations(self, room_state: InteriorRoomState) -> List[InteriorRecommendation]:
        recs = []
        target_mood = room_state.metadata.get("target_mood", "RELAXING")
        
        # 1. Ambience mismatch
        if target_mood == "RELAXING":
            colors = room_state.metadata.get("colors", [])
            if any(c in ["RED", "ORANGE", "NEON"] for c in [col.upper() for col in colors]):
                recs.append(InteriorRecommendation(
                    recommendation_id=str(uuid.uuid4()),
                    category=RecommendationCategory.MOOD,
                    title="Soften Color Palette",
                    description="Vibrant colors detected in a relaxing space. Consider neutral or cool tones to improve the ambience.",
                    priority=RecommendationPriority.MEDIUM,
                    impact_scores={"ambience": 15, "harmony": 10},
                    reasoning_trace=["Mood-color mismatch", "Psychological space requirement"]
                ))
                
        # 2. Lighting Scene
        lighting = room_state.metadata.get("lighting", {})
        if target_mood in ["RELAXING", "LUXURY"] and not lighting.get("has_dimmers"):
            recs.append(InteriorRecommendation(
                recommendation_id=str(uuid.uuid4()),
                category=RecommendationCategory.MOOD,
                title="Install Smart Dimmers",
                description="Ambient control is crucial for mood. Add dimmable lighting to allow for evening scene transitions.",
                priority=RecommendationPriority.MEDIUM,
                impact_scores={"ambience": 20, "luxury": 10},
                reasoning_trace=["Lighting control deficiency", "Mood flexibility requirement"]
            ))
            
        # 3. Material Harmony
        if target_mood == "WARM":
            materials = [m.upper() for m in room_state.metadata.get("materials", [])]
            if not any(m in materials for m in ["WOOD", "FABRIC", "TEXTILE"]):
                recs.append(InteriorRecommendation(
                    recommendation_id=str(uuid.uuid4()),
                    category=RecommendationCategory.MOOD,
                    title="Introduce Warm Textures",
                    description="Space feels cold. Add wood elements or textiles to enhance the 'Warm' mood requirement.",
                    priority=RecommendationPriority.MEDIUM,
                    impact_scores={"ambience": 15, "comfort": 10},
                    reasoning_trace=["Material-mood misalignment", "Tactile warmth deficiency"]
                ))
                
        return recs
