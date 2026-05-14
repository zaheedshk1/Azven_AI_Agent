from typing import List, Dict, Any
from ..models.emotional_models import EmotionalIntent, MoodType

class EmotionalConflictEngine:
    def __init__(self):
        pass

    def detect_conflicts(self, intent: EmotionalIntent, constraints: Dict[str, Any]) -> List[Dict[str, Any]]:
        conflicts = []
        
        # 1. Budget vs Luxury Conflict (Integration with Phase 25.6 logic)
        if intent.dominant_mood == MoodType.LUXURIOUS and constraints.get("budget_tier") == "ECONOMY":
            conflicts.append({
                "severity": "HIGH",
                "category": "Financial-Emotional Mismatch",
                "description": "Desire for high-end luxury mood conflicts with an Economy budget.",
                "resolution": "Suggest 'Minimal Luxury' or 'Premium Local' materials instead of imported ones."
            })
            
        # 2. Openness vs Privacy Conflict
        if constraints.get("open_layout", False) and intent.dominant_mood == MoodType.PRIVATE:
            conflicts.append({
                "severity": "MEDIUM",
                "category": "Spatial-Emotional Mismatch",
                "description": "Open floor plan conflicts with a high desire for privacy/seclusion.",
                "resolution": "Use decorative partitions, glass dividers, or internal levels to create 'perceived' privacy."
            })
            
        # 3. Social vs Calm Conflict
        if intent.dominant_mood == MoodType.SOCIAL and MoodType.CALM in intent.secondary_moods:
            conflicts.append({
                "severity": "LOW",
                "category": "Social-Emotional Conflict",
                "description": "Social energy for guests may disrupt the secondary goal of a calm/peaceful atmosphere.",
                "resolution": "Zoning: Keep social zones acoustically separated from private rest zones."
            })
            
        return conflicts
