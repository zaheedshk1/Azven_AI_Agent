from typing import List, Dict, Any
from ..models.visualization_models import ClientStory

class StorytellingEngine:
    """
    Generates professional client design explanations and narratives.
    """
    
    def generate_story(self, room_type: str, style_name: str, elements: List[Dict[str, Any]]) -> ClientStory:
        points = []
        
        # Style narrative
        points.append(f"This design celebrates the essence of {style_name}, focusing on balanced forms and refined aesthetics.")
        
        # Material narrative
        materials = list(set([e.get("material") for e in elements if e.get("material")]))
        if materials:
            points.append(f"The selection of {', '.join(materials[:2])} creates a sophisticated textural dialogue throughout the {room_type}.")
            
        # Lighting narrative
        lighting = [e.get("type") for e in elements if e.get("category") == "LIGHTING"]
        if lighting:
            points.append(f"Layered lighting, featuring {lighting[0]}, ensures the space remains vibrant yet warm across different times of day.")
            
        # Spatial narrative
        points.append(f"Furniture placement has been meticulously optimized to enhance natural flow and spatial openness.")
        
        intent = f"To create a {style_name.lower()} sanctuary that balances functional living with premium aesthetic expression."
        
        propositions = [
            "Enhanced spatial efficiency through AI optimization",
            "Luxury material coordination for timeless appeal",
            "Atmospheric lighting scenes for diverse mood requirements"
        ]
        
        return ClientStory(
            narrative_points=points,
            design_intent=intent,
            key_value_propositions=propositions
        )
