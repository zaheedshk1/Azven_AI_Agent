from typing import List, Dict, Any
from ..models.visualization_models import RenderGuidance

class RenderGuidanceEngine:
    """
    Symbolic render-preparation intelligence for interior AI.
    """
    
    def generate_guidance(self, elements: List[Dict[str, Any]], room_type: str) -> RenderGuidance:
        # Suggested views
        views = [
            {"name": "Main Entrance View", "position": [0, 1.6, 5], "target": [0, 1.2, 0], "focal_length": 24},
            {"name": "Corner Perspective", "position": [4, 1.6, 4], "target": [0, 1.2, 0], "focal_length": 35}
        ]
        
        # Focal elements from current design
        focal = []
        for e in elements:
            if "CHANDELIER" in e.get("type", "").upper() or "SOFA" in e.get("type", "").upper():
                focal.append(f"{e.get('type')} on {e.get('id', 'item')}")
        
        if not focal:
            focal.append(f"Main {room_type} focal wall")
            
        highlights = ["Material textures on focal wall", "Indirect lighting glow in cove"]
        
        sequence = [
            f"Establish overview of {room_type}",
            "Highlight material transitions (Marble to Wood)",
            "Showcase layered lighting impact",
            "Focus on bespoke furniture details"
        ]
        
        return RenderGuidance(
            suggested_camera_views=views,
            focal_elements=focal,
            lighting_highlights=highlights,
            storytelling_sequence=sequence
        )
