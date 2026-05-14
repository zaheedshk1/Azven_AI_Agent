from typing import List, Dict, Any

class CeilingStyleEngine:
    """
    Symbolic false ceiling intelligence for interior design.
    """
    
    def get_ceiling_recommendation(self, room_type: str, style_name: str) -> Dict[str, Any]:
        recommendations = {
            "LIVING_ROOM": {
                "LUXURY": ["Peripheral Cove Ceiling", "Double Layered Gypsum", "Central Chandelier Slot"],
                "MINIMALIST": ["Flat Seamless Gypsum", "Negative Profile Lighting"],
                "INDUSTRIAL": ["Exposed Concrete Finish", "Metal Grid Mesh", "Open Ceiling with Black Pipes"]
            },
            "BEDROOM": {
                "LUXURY": ["Cove Ceiling above Bed", "Soft Edge Gypsum", "Wallpapered Ceiling Section"],
                "MODERN": ["Simple L-Box Cove", "Peripheral Spotlights"]
            },
            "DINING_ROOM": {
                "TRADITIONAL": ["Coffered Ceiling", "Cornice Moldings", "Central Dome"]
            }
        }
        
        room_recs = recommendations.get(room_type.upper(), {})
        style_recs = room_recs.get(style_name.upper(), ["Standard Flat Ceiling", "Peripheral Spotlights"])
        
        return {
            "room_type": room_type,
            "style": style_name,
            "ceiling_types": style_recs,
            "height_optimization": self._get_height_logic(style_name)
        }

    def _get_height_logic(self, style_name: str) -> str:
        logic = {
            "LUXURY": "Maximize central height, drop peripherals for cove",
            "MINIMALIST": "Minimize drop, maintain maximum clear height",
            "INDUSTRIAL": "Zero drop, maximize volume",
            "TRADITIONAL": "Symmetric coffering, moderate drop"
        }
        return logic.get(style_name.upper(), "Standard 150mm drop for services")
