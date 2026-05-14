from typing import List, Dict, Any
from ..models.emotional_models import MoodType, EmotionalZone

class EmotionalStyleMapper:
    def __init__(self):
        self.style_map = {
            MoodType.CALM: {
                "palette": ["Beige", "Soft Grey", "Sage Green"],
                "lighting": "Indirect warm lighting, 2700K",
                "materials": "Matte finishes, linen, light oak",
                "proportion": "Low-profile furniture, balanced symmetry"
            },
            MoodType.LUXURIOUS: {
                "palette": ["Champagne", "Deep Charcoal", "Gold Accents"],
                "lighting": "Layered lighting, crystal chandeliers, accent spots",
                "materials": "Polished marble, velvet, brass, walnut",
                "proportion": "Grand scale, vertical emphasis, focal symmetry"
            },
            MoodType.COZY: {
                "palette": ["Terracotta", "Warm Brown", "Oatmeal"],
                "lighting": "Soft table lamps, warm dimming, 2200K",
                "materials": "Wool, chunky knits, reclaimed wood, leather",
                "proportion": "Enveloped seating, intimate clusters"
            },
            MoodType.PRODUCTIVE: {
                "palette": ["Cool Blue", "Off-white", "Natural Wood"],
                "lighting": "Task-focused, 4000K, high CRI",
                "materials": "Acoustic felt, ergonomic mesh, laminate",
                "proportion": "Linear organization, visual clarity"
            }
        }

    def map_mood_to_zones(self, dominant_mood: MoodType, rooms: List[str]) -> List[EmotionalZone]:
        zones = []
        for room in rooms:
            mood = self._determine_room_mood(room, dominant_mood)
            style = self.style_map.get(mood, self.style_map[MoodType.CALM])
            
            zones.append(EmotionalZone(
                room_name=room,
                target_mood=mood,
                lighting_intent=style["lighting"],
                material_vibe=style["materials"],
                spatial_proportion_goal=style["proportion"]
            ))
        return zones

    def _determine_room_mood(self, room: str, dominant_mood: MoodType) -> MoodType:
        # Default behavior: most rooms follow dominant mood, 
        # but some have functional overrides.
        room_lower = room.lower()
        if any(w in room_lower for w in ["office", "study"]):
            return MoodType.PRODUCTIVE
        if any(w in room_lower for w in ["bedroom", "spa"]):
            return MoodType.CALM if dominant_mood != MoodType.COZY else MoodType.COZY
        return dominant_mood
