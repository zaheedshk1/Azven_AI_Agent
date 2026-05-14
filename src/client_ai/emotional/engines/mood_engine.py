from typing import List, Dict, Any
from ..models.emotional_models import MoodType, EmotionalIntent

class MoodInterpretationEngine:
    def __init__(self):
        self.keyword_map = {
            "peaceful": MoodType.CALM,
            "quiet": MoodType.CALM,
            "serene": MoodType.CALM,
            "warm": MoodType.COZY,
            "intimate": MoodType.COZY,
            "comfortable": MoodType.COZY,
            "premium": MoodType.LUXURIOUS,
            "elegant": MoodType.LUXURIOUS,
            "expensive": MoodType.LUXURIOUS,
            "work": MoodType.PRODUCTIVE,
            "focus": MoodType.PRODUCTIVE,
            "efficient": MoodType.PRODUCTIVE,
            "bright": MoodType.ENERGETIC,
            "active": MoodType.ENERGETIC,
            "simple": MoodType.MINIMAL,
            "clean": MoodType.MINIMAL,
            "healthy": MoodType.WELLNESS,
            "natural": MoodType.WELLNESS,
            "party": MoodType.SOCIAL,
            "guests": MoodType.SOCIAL,
            "alone": MoodType.PRIVATE,
            "secluded": MoodType.PRIVATE,
            "zen": MoodType.MEDITATIVE,
            "yoga": MoodType.MEDITATIVE
        }

    def infer_intent(self, client_input: str, preferences: Dict[str, Any]) -> EmotionalIntent:
        """
        Infers emotional intent from natural language and structured preferences.
        """
        text = client_input.lower()
        found_moods = {}
        
        # 1. Keyword Analysis
        for kw, mood in self.keyword_map.items():
            if kw in text:
                found_moods[mood] = found_moods.get(mood, 0) + 1
                
        # 2. Preference Integration
        lifestyle = preferences.get("lifestyle", [])
        for ls in lifestyle:
            if "luxury" in ls.lower():
                found_moods[MoodType.LUXURIOUS] = found_moods.get(MoodType.LUXURIOUS, 0) + 2
            if "minimal" in ls.lower():
                found_moods[MoodType.MINIMAL] = found_moods.get(MoodType.MINIMAL, 0) + 2
                
        if not found_moods:
            return EmotionalIntent(
                dominant_mood=MoodType.CALM,
                intent_logic=["Defaulting to CALM due to no strong signals."],
                confidence=0.3
            )
            
        # Sort by frequency
        sorted_moods = sorted(found_moods.items(), key=lambda x: x[1], reverse=True)
        dominant = sorted_moods[0][0]
        secondary = [m[0] for m in sorted_moods[1:3]]
        
        logic = [f"Detected '{dominant.value}' as primary emotional goal based on keywords and lifestyle."]
        if secondary:
            logic.append(f"Secondary emotional layers: {', '.join([m.value for m in secondary])}.")
            
        return EmotionalIntent(
            dominant_mood=dominant,
            secondary_moods=secondary,
            intent_logic=logic,
            confidence=min(0.9, 0.4 + (found_moods[dominant] * 0.1))
        )

    def detect_contradictions(self, intent: EmotionalIntent) -> List[str]:
        conflicts = []
        antonyms = {
            MoodType.SOCIAL: MoodType.PRIVATE,
            MoodType.ENERGETIC: MoodType.CALM,
            MoodType.LUXURIOUS: MoodType.MINIMAL
        }
        
        all_moods = [intent.dominant_mood] + intent.secondary_moods
        for m1, m2 in antonyms.items():
            if m1 in all_moods and m2 in all_moods:
                conflicts.append(f"Emotional contradiction: Desire for both {m1.value} and {m2.value} detected.")
                
        return conflicts
