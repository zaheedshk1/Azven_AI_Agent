from typing import List, Dict, Any, Optional
from src.client_ai.requirements.models.requirement_models import DesignIntent

class IntentClassifier:
    """Classifies the primary and secondary design intents of a client."""

    INTENT_SIGNALS = {
        "LUXURY": ["LUXURY", "Italian Marble", "Italian Luxury", "Home Theatre", "Premium Finishes"],
        "WELLNESS": ["WELLNESS", "Yoga Space", "Meditative Zone", "Natural Light focus", "Spa Bathroom"],
        "SOCIAL": ["SOCIAL", "Open Living", "Formal Dining", "Guest Lounge", "FREQUENTLY", "LIFESTYLE_1"],
        "PRODUCTIVITY": ["PRODUCTIVITY", "Private Office", "Workstation", "Work from home", "WORK_1", "WORK_2"],
        "PRIVACY": ["PRIVACY", "High Privacy", "Acoustic Insulation", "Acoustic Pod"],
        "MINIMALIST": ["MINIMALIST", "Minimal", "Low storage requirements", "clutter-free"]
    }

    def classify_intent(self, profile_data: Dict[str, Any], questionnaire_data: Dict[str, Any]) -> DesignIntent:
        """
        Infers design intent from profile and questionnaire results.
        """
        scores = {}
        all_signals = []
        
        # Collect signals from questionnaire answers
        for q_id, val in questionnaire_data.get("answers", {}).items():
            all_signals.append(q_id) # Add question ID as a signal
            if isinstance(val, str):
                all_signals.append(val)
            elif isinstance(val, list):
                all_signals.extend(val)
            elif val is True:
                all_signals.append(f"{q_id}_TRUE")

        # Collect signals from profile categories/lifestyle
        all_signals.extend(profile_data.get("lifestyle", []))
        if profile_data.get("category") == "LUXURY_CLIENT":
            all_signals.append("LUXURY")
            all_signals.append("LUXURY") # Double weight
        if profile_data.get("category"):
            all_signals.append(profile_data.get("category"))

        # Score intents
        for intent, signals in self.INTENT_SIGNALS.items():
            score = 0
            matched_signals = []
            for s in all_signals:
                for signal in signals:
                    if signal.lower() in str(s).lower():
                        score += 1
                        matched_signals.append(signal)
            if score > 0:
                scores[intent] = {"score": score, "signals": list(set(matched_signals))}

        if not scores:
            return DesignIntent(id="INT_0", primary_intent="NEUTRAL", confidence=0.5, reasoning=["No strong intent signals detected"])

        sorted_intents = sorted(scores.items(), key=lambda x: x[1]["score"], reverse=True)
        primary = sorted_intents[0][0]
        secondaries = [i[0] for i in sorted_intents[1:]]
        
        reasoning = [f"Primary intent '{primary}' detected due to: {', '.join(scores[primary]['signals'])}"]
        
        return DesignIntent(
            id=f"INT_{primary}",
            primary_intent=primary,
            secondary_intents=secondaries,
            confidence=min(0.9, 0.5 + (len(scores[primary]['signals']) * 0.1)),
            reasoning=reasoning
        )

class EmotionalMapper:
    """Maps emotional intent and statements to architectural logic."""

    EMOTIONAL_LOGIC = {
        "CALM": {
            "lighting": "Soft/Indirect",
            "acoustics": "High Buffering",
            "palette": "Warm Neutrals",
            "clutter": "Low/Hidden Storage"
        },
        "ENERGIZING": {
            "lighting": "Bright/Natural",
            "acoustics": "Moderate",
            "palette": "Vibrant/Contrasting",
            "clutter": "Visible Accents"
        },
        "LUXURIOUS": {
            "lighting": "Feature/Chandelier",
            "materials": "Polished/Premium",
            "space": "Expansive/Formal"
        }
    }

    def map_emotion(self, statement: str) -> Dict[str, Any]:
        """
        Translates a natural language emotional goal into design parameters.
        """
        statement_upper = statement.upper()
        results = {}
        
        if "CALM" in statement_upper or "PEACEFUL" in statement_upper:
            results["CALM"] = self.EMOTIONAL_LOGIC["CALM"]
        if "LUXURY" in statement_upper or "PREMIUM" in statement_upper:
            results["LUXURY"] = self.EMOTIONAL_LOGIC["LUXURIOUS"]
        if "ENERGETIC" in statement_upper or "VIBRANT" in statement_upper:
            results["ENERGIZING"] = self.EMOTIONAL_LOGIC["ENERGIZING"]
            
        return results
