from typing import List, Dict, Any

class LightingStyleEngine:
    """
    Symbolic lighting intelligence for interior design.
    """
    
    def get_room_lighting_recommendation(self, room_type: str, style_name: str) -> Dict[str, Any]:
        recommendations = {
            "LIVING_ROOM": {
                "LUXURY": ["Layered Lighting", "Central Chandelier", "Cove Lighting", "Focus TV Wall Lighting"],
                "MINIMALIST": ["Recessed Spotlights", "Hidden Cove", "Natural Light Focus"],
                "INDUSTRIAL": ["Track Lighting", "Metal Pendants", "Edison Bulbs"]
            },
            "BEDROOM": {
                "LUXURY": ["Warm Indirect Lighting", "Bedside Pendants", "Cove Lighting"],
                "SCANDINAVIAN": ["Soft Warm Lamps", "Natural Light", "Simple Pendant"],
                "MINIMALIST": ["Integrated Headboard Lighting", "Dimmable Recessed Lights"]
            },
            "KITCHEN": {
                "MODERN": ["Under-cabinet Task Lighting", "Profile Lighting", "Recessed Downlights"],
                "INDUSTRIAL": ["Heavy Metal Pendants", "Track Lights"]
            }
        }
        
        room_recs = recommendations.get(room_type.upper(), {})
        style_recs = room_recs.get(style_name.upper(), ["General Ambient Lighting", "Standard Spotlights"])
        
        return {
            "room_type": room_type,
            "style": style_name,
            "lighting_types": style_recs,
            "mood": self._infer_mood(style_name)
        }

    def _infer_mood(self, style_name: str) -> str:
        moods = {
            "LUXURY": "Sophisticated & Warm",
            "MINIMALIST": "Clean & Bright",
            "SCANDINAVIAN": "Cozy & Soft",
            "INDUSTRIAL": "Moody & Edgy",
            "TRADITIONAL": "Grand & Formal"
        }
        return moods.get(style_name.upper(), "Standard Ambiance")
